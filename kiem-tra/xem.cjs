const {chromium}=require('playwright'),assert=require('assert'), cfg=require('./trang.json')
const home='https://xuanthuygplx.vn'
;(async()=>{
 const browser=await chromium.launch({channel:'chrome'})
 try{
 for(const w of [360,1280]){
 const p=await browser.newPage({viewport:{width:w,height:850},colorScheme:w===360?'dark':'light'})
 p.setDefaultTimeout(13000)
 await p.route('**/*',r=>r.request().method()==='GET'&&new URL(r.request().url()).origin===home?r.continue():r.abort())
 for(let [slug,term] of cfg.pages){
 let ok=false
 for(let n=0;n<15&&!ok;n++){
 const resp=await p.goto(home+'/'+(slug?slug+'/':'')+'?kiem='+cfg.id+n,{waitUntil:'domcontentloaded'})
 if(resp.status()==200){
 if(term==='@hoi'){
 if(!slug){await p.evaluate(()=>window.scrollTo({top:document.body.scrollHeight,behavior:'instant'}));await p.waitForFunction(()=>!document.body.classList.contains('dang-dien'))}
 await p.click('#mo')
 if(await p.getByRole('button',{name:'Đăng ký thế nào?',exact:true}).count()){
 await p.getByRole('button',{name:'Đăng ký thế nào?',exact:true}).click()
 assert.equal(await p.locator('#ch a').count(),2)
 await p.getByRole('button',{name:'Hỏi câu khác',exact:true}).click()
 await p.getByRole('button',{name:'Vào nhóm Zalo lớp',exact:true}).click()
 assert.equal(await p.locator('#ch a[href^="https://zalo.me/"]').count(),2)
 ok=true
 }
 }else ok=(await p.locator('body').textContent()).includes(term)
 }
 if(!ok)await p.waitForTimeout(5500)
 }
 assert(ok,slug+' chưa có nội dung mới')
 await p.evaluate(()=>document.fonts.ready)
 assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&document.querySelector('h1')&&[...document.images].every(i=>!i.complete||i.naturalWidth>0)))
 console.log('DA XEM',slug,w)
 }
 await p.close()
 }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})