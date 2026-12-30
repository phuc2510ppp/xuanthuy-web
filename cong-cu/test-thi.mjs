import {readFileSync} from 'node:fs'
import assert from 'node:assert/strict'
import {draw,grade,pools,feedback} from '../src/thi/de.mjs'
const bank=JSON.parse(readFileSync('src/thi/cau-hoi.json'))
const rules=JSON.parse(readFileSync('config.json')).thi_thu
const check={m:[8,1,1,1,0,8,6],B:[8,1,1,1,1,9,9],C1:[10,1,1,2,1,10,10],C:[10,1,1,2,1,14,11],D:[10,1,1,2,1,16,14]}
assert.equal(Object.keys(rules.hang).length,15)
assert.equal(bank.key.length,601)
for(let i=1;i<=600;i++){
 assert(bank.key[i]>=1&&bank.key[i]<=bank.count[i]&&bank.count[i]>=2&&bank.count[i]<=4)
 assert.equal(readFileSync('public/thi/'+i+'.webp').toString('ascii',8,12),'WEBP')
}
let tries=0
for(const [name,spec] of Object.entries(rules.hang)){
 const groups=pools(bank,spec),all=groups.flat(),pool=spec.bo
 const quota=rules.cau_truc[spec.mau]
 assert.deepEqual(quota,check[spec.mau])
 assert.equal(new Set(all).size,{a:250,b1:300,all:600}[pool])
 assert.equal(groups[1].length,{a:20,b1:30,all:60}[pool])
 const seen=new Set()
 let previous=[]
 for(let i=0;i<1000;i++){
   const ids=draw(groups,quota,previous)
   assert(ids.some(n=>!previous.includes(n)))
   assert.equal(new Set(ids).size,ids.length)
   assert.deepEqual(groups.map(g=>ids.filter(n=>g.includes(n)).length),quota)
   const perfect=Object.fromEntries(ids.map(n=>[n,bank.key[n]]))
   assert.equal(grade(ids,perfect,bank.key,groups[1],spec.dat).passed,true)
   const critical=ids.find(n=>groups[1].includes(n))
   const fail=grade(ids,{...perfect,[critical]:bank.key[critical]%bank.count[critical]+1},bank.key,groups[1],spec.dat)
   assert(!fail.passed&&fail.failed&&fail.score===ids.length-1)
   const regular=ids.filter(n=>n!==critical)
   for(const id of regular.slice(0,ids.length-spec.dat))delete perfect[id]
   assert(grade(ids,perfect,bank.key,groups[1],spec.dat).passed)
   delete perfect[regular.at(-1)]
   assert(!grade(ids,perfect,bank.key,groups[1],spec.dat).passed)
   previous=ids
   ids.forEach(n=>seen.add(n))
   tries++
 }
 assert.equal(seen.size,all.length)
}
const rows=[1,2,3].map(id=>({id,group:5,status:id===2?'wrong':'correct',ms:id===1?50001:6000}))
const f=feedback(rows,[{rows},{rows}],45000,rules.danh_gia)
assert.equal(f.weak[0].group,5)
assert.equal(f.repeatWrong[0].id,2)
assert.equal(f.repeatSlow[0].id,1)
console.log('OK',tries,'random exams, 600 cards, 15 categories, thresholds, fatal and feedback')
