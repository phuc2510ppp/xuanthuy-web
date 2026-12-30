const {chromium}=require('playwright'),assert=require('node:assert')
const home=process.argv[2]||'https://xuanthuygplx.vn'
const urls=['','dang-ky-xe-may','dang-ky-o-to','gioi-thieu','dua-don','hoc-phi','doi-bang','lien-he','hoi-dap','tin-tuc','lich-thi','quyen-rieng-tu']
;(async()=>{
 const b=await chromium.launch({channel:'chrome'})
 try{
 for(const width of [360,390])for(const colorScheme of ['light','dark']){
 const p=await b.newPage({viewport:{width,height:800},colorScheme,isMobile:true,hasTouch:true})
 let sent=0,forms=0
 await p.route('**/*',r=>{
   if(r.request().method()!=='GET'){if(r.request().method()==='POST'&&r.request().url().includes('script.google.com'))sent++;return r.abort()}
   return new URL(r.request().url()).origin===home?r.continue():r.abort()
 })
 for(const u of urls){
 const resp=await p.goto(home+'/'+(u?u+'/':''),{waitUntil:'domcontentloaded',timeout:20000})
 assert.equal(resp.status(),200,u)
 await p.evaluate(()=>document.fonts.ready)
 let issues=await p.evaluate(()=>{
 let issues=[]
 if(document.documentElement.scrollWidth>innerWidth)issues.push('overflow')
 for(const el of document.querySelectorAll('main h1,main h2,main h3,main p,main a.btn,main button,main label,main li,header button,header a.btn')){
 if(!el.getClientRects().length||el.closest('.scroll,[hidden],.bay[aria-hidden=true]')||el.clientWidth===0)continue
 let r=el.getBoundingClientRect()
 if(r.left< -1||r.right>innerWidth+1||el.scrollWidth>el.clientWidth+2)issues.push(el.tagName+' '+el.className+' '+el.textContent.trim().slice(0,28))
 }
 return issues
 })
 if(issues.length) console.log("LAYOUT",u,width,colorScheme,JSON.stringify(issues.slice(0,6)))
 assert.equal(issues.length,0)
 const submit=p.locator('form#don button[type=submit]')
 if(await submit.count()){
 forms++
 for(let y of [0.88,0.5,0.18]){
 await submit.evaluate((e,y)=>window.scrollTo({top:scrollY+e.getBoundingClientRect().top-innerHeight*y,behavior:'instant'}),y)
 await p.waitForTimeout(180)
 const clear=await submit.evaluate(e=>{
 const a=e.getBoundingClientRect()
 return [...document.querySelectorAll('.bar a,.bar button')].every(x=>{const r=x.getBoundingClientRect();return getComputedStyle(x).visibility==='hidden'||a.bottom<=r.top||a.top>=r.bottom||a.right<=r.left||a.left>=r.right})
 })
 assert(clear,'Overlap '+u+' '+width+' '+y)
 }
 }
 }
 console.log('MOBILE',width,colorScheme,'pages',urls.length,'forms',forms,'POST',sent)
 assert(forms===3&&sent===0)
 await p.close()
 }
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})