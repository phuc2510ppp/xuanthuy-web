import {readFileSync} from 'node:fs'
import assert from 'node:assert/strict'
import {draw,grade,pools,feedback,pick,changeType} from '../src/thi/de.mjs'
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
const rubric=rules.danh_gia
function sample(answers,ms=10000,group=5){
 const p=answers.reduce(pick,null)
 return {group,ms,status:!p?'blank':p.answer===1?'correct':'wrong',change:p?changeType(p,1):''}
}
assert.deepEqual([1,1,2,2,1].reduce(pick,null),{first:1,answer:1,changes:2})
assert.deepEqual([[1],[1,2],[2,1],[2,3],[2,1,2]].map(a=>sample(a).change),['','lost','fixed','other','back'])
const good=sample([1]),bad=sample([1,2]),blank=sample([])
const rate=rows=>feedback(rows,45000,rubric)
const few=rate([bad,bad,bad,bad,blank,blank])
assert(!few.groups[0].enough&&!few.weak.length)
const ok=rate([good,good,good,good,bad,blank])
assert(ok.groups[0].enough&&!ok.weak.length&&!ok.hesitant)
const review=rate([bad,bad,good,sample([2,1],45001),sample([1],45000),sample([],90000,1)])
assert.equal(review.weak[0].group,5)
assert.equal(review.slow.length,2)
assert.equal(review.critical[0].status,'blank')
assert.equal(review.fixed,1)
assert.equal(review.lost,2)
assert(review.hesitant)
assert.equal(rate([sample([2],1000,1)]).critical.length,1)
assert.deepEqual(rate([good,good,good,good,good]).weak,[])

const partial=rate([bad,blank,blank,blank,blank,blank])
assert.equal(partial.priority.length,0)
assert.equal(partial.groups[0].answered,1)
const groupRows=(group,n,correct)=>Array.from({length:n},(_,i)=>sample([i<correct?1:2],10000,group))
const example=rate([...groupRows(0,8,4),...groupRows(1,1,1),...groupRows(2,1,0),...groupRows(3,1,1),...groupRows(5,8,0),...groupRows(6,6,1)])
assert.deepEqual(example.priority.map(g=>[g.group,g.wrong]),[[5,8],[6,5]])
assert.equal(example.critical.length,0)
const timing=rate([sample([2],46000),sample([1],47000),sample([],48000)])
assert.equal(timing.slowWrong.length,1)
assert.equal(rate(groupRows(6,6,6)).strengths[0].group,6)
assert.equal(rate([...groupRows(6,5,5),sample([],10000,6)]).strengths.length,0)
assert.equal(rate([{...good,changes:2},{...bad,changes:1}]).changed.length,2)
console.log('OK',tries,'random exams, 600 cards, 15 categories, thresholds, fatal, changes, feedback and priorities')
