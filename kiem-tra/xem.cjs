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
 await kiemTraOnThi(browser)
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})

async function kiemTraOnThi(b){
 for(const width of [360,390,600,1120,1121,1180,1260,1261,1280,1440]){
 const colorScheme=width==390||width==1280?'dark':'light'
 const p=await b.newPage({viewport:{width,height:880},colorScheme})
 await p.route('**/*',r=>r.request().method()==='GET'&&new URL(r.request().url()).origin===home?r.continue():r.abort())
 let resp=await p.goto(home+'/?kiem=menuA1-'+width,{waitUntil:'domcontentloaded'})
 assert.equal(resp.status(),200)
 if(await p.locator('#mo-menu').isVisible())await p.locator('#mo-menu').click()
 const start=p.locator('#muc a').nth(1)
 assert.equal((await start.innerText()).trim(),'Ôn thi')
 await start.click()
 await p.waitForURL(home+'/thi-thu-a1/')
 resp=await p.reload({waitUntil:'domcontentloaded'})
 assert.equal(resp.status(),200)
 await p.evaluate(()=>document.fonts.ready)
 const menu=p.locator('#mo-menu')
 if(await menu.isVisible())await menu.click()
 const a=p.locator('#muc a').nth(1)
 assert.equal((await a.innerText()).trim(),'Ôn thi')
 assert.equal(await a.getAttribute('aria-current'),'page')
 let layout=await p.evaluate(()=>{
 let E=s=>document.querySelector(s),d=E('.dk2').getBoundingClientRect(),o=E('#muc').getBoundingClientRect()
 return [document.documentElement.scrollWidth,Math.round(d.right),Math.round(o.right),Math.round(d.left),E('.onthi-dau img').naturalWidth]
 })
 console.log('CHECK',width,layout.join(','))
 if(layout[0]>width||layout[1]>width||layout[2]>width||((!await menu.isVisible())&&layout[2]>layout[3]))throw Error('OVERFLOW '+width)
 await a.click()
 await p.waitForSelector('.onthi-dau a')
 await p.evaluate(()=>document.fonts.ready)
 assert.equal(await p.locator('.onthi-dau a').getAttribute('href'),'https://csgt.bocongan.gov.vn/index.php/trac-nghiem-gplx/de-thi-a1')
 assert.equal(await p.locator('.onthi-ds a').count(),3)
 assert(await p.locator('.onthi-dau img').evaluate(async img=>{await img.decode();return img.naturalWidth>0}))
 if([360,1280].includes(width))for(let slug of ['on-ly-thuyet-a1','meo-nho-250-cau-ly-thuyet-a1']){
 await p.goto(home+'/'+slug+'/?kiem=menuA1-'+width)
 assert.equal(await p.locator('article a[href$="thi-thu-a1/"]').count(),1)
 }
 await p.close()
 }
}
