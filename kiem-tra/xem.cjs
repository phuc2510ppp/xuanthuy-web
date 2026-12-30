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

async function kiemTraOnThi(browser){
 const homeURL=home
 const local=false
 for(const w of [360,1280]){
 const page=await browser.newPage({viewport:{width:w,height:w<700?800:900},colorScheme:[390,1280].includes(w)?'dark':'light'})
 const errs=[]
 page.on('pageerror',e=>errs.push(e.message))
 page.setDefaultTimeout(20000)
 await page.route('**/*',r=>r.request().method()==='GET'&&new URL(r.request().url()).origin===homeURL?r.continue():r.abort())
 const url=homeURL+'/thi-thu-a1/?test=xt31'+w
 await page.goto(homeURL+'/?xtmenu31='+w)
 if(await page.locator('#mo-menu').isVisible())await page.locator('#mo-menu').click()
 const a=page.locator('#muc a').nth(1)
 assert.equal((await a.innerText()).trim(),'Ôn thi')
 await a.click()
 await page.waitForURL(homeURL+'/thi-thu-a1/')
 await page.waitForSelector('[data-hang]:enabled')
 await page.clock.install()
 await page.goto(url)
 const click=s=>page.locator(s).first().click()
 const action=a=>click('[data-act="'+a+'"]')
 const screen=async name=>{
  await page.evaluate(()=>document.fonts.ready)
  if(local&&[360,1280].includes(w))await page.screenshot({path:'check/'+name+w+'v3.png'})
  assert.equal(page.url(),url)
  assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
  assert.deepEqual(errs,[])
 }
 await page.waitForSelector('[data-hang]:enabled')
 assert.equal(await page.locator('[data-hang]').count(),15)
 await screen('chon')
 assert(await page.locator('[data-hang]').evaluateAll(bs=>bs.every(b=>{let r=b.getBoundingClientRect();return r.right<=innerWidth})))
 if(w===360)assert(await page.evaluate(()=>document.querySelector('.luoi-hang').getBoundingClientRect().right<=document.querySelector('.bar').getBoundingClientRect().left))
 await click('[data-hang=A1]')
 await screen('sau')
 await action('start')
 const wait=()=>page.waitForSelector('[data-pick]:enabled')
 await wait()
 await screen('de')
 assert.equal(await page.locator('#thi-grid button').count(),25)
 await page.clock.fastForward(5000)
 await click('[data-pick="1"]')
 await action('next');await wait()
 await page.clock.fastForward(2000)
 await action('prev');await wait()
 await page.clock.fastForward(46000)
 assert.equal(await page.locator('[data-pick="1"]').getAttribute('aria-pressed'),'true')
 await action('zoom');await action('close')
 await action('submit');await action('yes')
 await screen('kq')
 const res=await page.evaluate(()=>JSON.parse(localStorage.getItem('xt:thi:2025:v1:A1'))[0])
 assert.equal(res.rows.length,25)
 assert(res.rows[0].ms>=50000&&res.rows[1].ms>=1500)
 assert.equal(res.rows.filter(r=>r.status==='blank').length,24)
 await action('view')
 await page.waitForSelector('.thi-note')
 await action('result');await action('retry');await wait()
 assert.equal(await page.locator('#thi-grid button').count(),25-res.score)
 await action('leave');await action('yes')
 await action('start');await wait()
 await page.clock.fastForward(1140000)
 await page.waitForSelector('.thi-box h1')
 assert((await page.innerText('#phong-thi')).includes('Hết giờ'))
 const again=await page.evaluate(()=>JSON.parse(localStorage.getItem('xt:thi:2025:v1:A1')).at(-1))
 assert(again.rows.some(r=>!res.rows.some(a=>r.id===a.id)))
 await action('home')
 if(w===360||w===1280)for(const h of ['A','B1','B','C','C1','D','D1','D2','BE','C1E','CE','D1E','D2E','DE']){
  await click('[data-hang='+h+']');await action('start');await wait()
  assert.equal(await page.locator('#thi-grid button').count(),({A:25,B1:25,B:30,C1:35,C:40})[h]||45)
  await action('leave');await action('yes');await action('home')
 }
 await screen('cuoi')
 console.log('THI_OK',w,errs)
 for(const slug of ['on-ly-thuyet-a1','meo-nho-250-cau-ly-thuyet-a1']){
 await page.goto(homeURL+'/'+slug+'/?check31='+w)
 assert.equal(await page.locator('article a[href$="thi-thu-a1/"]').count(),1)
 }
 await page.close()
}
}
