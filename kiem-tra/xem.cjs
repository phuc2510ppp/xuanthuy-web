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
 const page=await browser.newPage({viewport:{width:w,height:w<700?800:w===1280?640:600},colorScheme:[390,1280].includes(w)?'dark':'light'})
 const errs=[],sent=[]
 page.on('request',r=>{if(r.method()!=='GET'||r.url().includes('KiemThu'))sent.push(r.method())})
 page.on('pageerror',e=>errs.push(e.message))
 page.setDefaultTimeout(20000)
 await page.route('**/*',r=>r.request().method()==='GET'&&new URL(r.request().url()).origin===homeURL?r.continue():r.abort())
 const url=homeURL+'/thi-thu-a1/?test=xtA8v1'+w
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
  if(local)await page.screenshot({path:'check/'+name+w+'v6.png'})
  assert.equal(page.url(),url)
  assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
  assert.deepEqual(errs,[])
 }
 await page.waitForSelector('[data-hang]:enabled')
 assert.equal(await page.locator('[data-hang]').count(),15)
 await screen('chon')
 assert(await page.evaluate(async()=>{
   const menu=document.querySelector('.menu')
   if(!getComputedStyle(menu).backgroundImage.includes('anh/chan-troi-menu.webp'))return false
   const pic=new Image()
   pic.src='/anh/chan-troi-menu.webp'
   await pic.decode()
   return pic.naturalWidth>1200&&[...menu.querySelectorAll('.dk2 a')].every(a=>a.getBoundingClientRect().right<=innerWidth && a.scrollWidth<=a.clientWidth+2)
 }))
 console.log('MENU_OK',w)
 assert(await page.locator('[data-hang]').evaluateAll(bs=>bs.every(b=>{let r=b.getBoundingClientRect();return r.right<=innerWidth})))
 if(w===360)assert(await page.evaluate(()=>document.querySelector('.luoi-hang').getBoundingClientRect().right<=document.querySelector('.bar').getBoundingClientRect().left))
 await click('[data-hang=A1]')
 await screen('sau')
 assert.equal(await page.locator('#thi-time').count(),0)
 await page.fill('#ten-thi','KiemThu <i>Lan</i>')
 await page.clock.fastForward(30000)
 await action('start')
 const wait=()=>page.waitForSelector('[data-pick]:enabled')
 await wait()
 const controls=async()=>{
   const info=await page.evaluate(()=>{
     const box=s=>document.querySelector(s).getBoundingClientRect()
     const bar=box('.thi-controls'),img=box('.thi-img')
     return {top:bar.top,bottom:bar.bottom,grid:box('#thi-grid').right,img:img.left,
       fit:bar.bottom<=innerHeight+1&&bar.top>60&&bar.right<=innerWidth&&[...document.querySelectorAll('.thi-controls button')].every(b=>b.getBoundingClientRect().bottom<=innerHeight+1),
       scroll:scrollY}
   })
   assert(info.fit,JSON.stringify(info))
   if(w>=881)assert(info.grid<info.img)
   return info
 }
 await screen('de')
 const initial=await controls()
 assert.match(await page.innerText('#thi-time'),/^(19:00|18:5\d)$/)
 assert.equal(await page.locator('#thi-grid button').count(),25)
 await page.clock.fastForward(5000)
 await click('[data-pick="1"]')
 await action('next');await wait()
 const next=await controls()
 if(w>=881)assert(Math.abs(next.top-initial.top)<1&&next.scroll===initial.scroll)
 await page.clock.fastForward(2000)
 await action('prev');await wait()
 // Câu 8 ở đề đầu chưa được nạp trước. Ở đề sau có thể trùng ảnh đã xem.
 await page.route('**/thi/*.webp',r=>r.abort('internetdisconnected'))
 await click('#thi-grid button[data-index="7"]')
 await page.waitForSelector('#thi-error:not([hidden])',{state:'attached'})
 await page.unroute('**/thi/*.webp')
 await action('reload');await wait()
 await click('#thi-grid button[data-index="0"]');await wait()
 await page.clock.fastForward(46000)
 assert.equal(await page.locator('[data-pick="1"]').getAttribute('aria-pressed'),'true')
 await click('[data-pick="1"]')
 await page.keyboard.press('Digit2')
 assert.equal(await page.locator('[data-pick="2"]').getAttribute('aria-pressed'),'true')
 await page.keyboard.press('Numpad1')
 assert.equal(await page.locator('[data-pick="1"]').getAttribute('aria-pressed'),'true')
 await action('zoom');await action('close')
 await action('submit');await action('yes')
 await screen('kq')
 assert.equal(await page.innerText('#thi-ten-kq'),'cho KiemThu <i>Lan</i>')
 assert.equal(await page.locator('#thi-ten-kq i').count(),0)
 assert.equal(await page.locator('.thi-lop a').count(),3)
 const score=Number(await page.locator('.thi-score b').first().innerText())
 const data=()=>page.locator('.thi-ct tbody tr').evaluateAll(rs=>rs.map(tr=>[...tr.cells].map(td=>td.innerText)))
 const res=await data()
 assert.equal(res.length,25)
 assert(parseFloat(res[0][3])>=50&&parseFloat(res[1][3].replace(',','.'))>=1.5)
 assert.match(res[0][1],/Đổi 2 lần/)
 assert.match(res[0][4],/Về lựa chọn đầu/)
 assert.equal(res.filter(r=>r[4].includes('Bỏ trống')).length,24)
 assert(!(await page.innerText('.thi-kq')).includes('Chưa đủ bài để nhận xét'))
 assert.equal(await page.locator('.thi-kq table tr:has(button.thi-link)').count()>=3,true)
 assert((await page.innerText('.thi-kq')).includes('Hạng A1 cần 21/25'))
 assert(await page.evaluate(()=>getComputedStyle(document.body).fontFamily.includes('Times New Roman')))
 assert.equal(await page.locator('.dk2 img').count(),2)
 assert(await page.locator('.dk2 img').evaluateAll(imgs=>imgs.every(img=>img.naturalWidth>0&&img.getBoundingClientRect().width>0)))
 assert((await page.textContent('.dk2')).replace(/\s+/g,' ').includes('Đăng Ký học Xe máy'))
 const privateCheck=async()=>{
  assert.deepEqual(sent,[])
  assert(await page.evaluate(()=>!Object.keys(localStorage).concat(Object.keys(sessionStorage)).some(k=>k.includes('xt:thi'))))
 }
 await privateCheck()
 await action('view')
 await page.waitForSelector('.thi-note')
 await action('result');await action('retry');await wait()
 assert.equal(await page.locator('#thi-grid button').count(),25-score)
 await action('leave');await action('yes')
 await action('start');await wait()
 await page.clock.fastForward(1140000)
 await page.waitForSelector('.thi-box h1')
 assert((await page.innerText('#phong-thi')).includes('Hết giờ'))
 assert.equal((await data()).filter(r=>r[4].includes('Bỏ trống')).length,25)
 assert.equal(await page.locator('.thi-lop').count(),1)
 assert(await page.locator('.thi-crit').isVisible())
 await action('start');await wait()
 if(w>=881){
   for(let i of [14,20,24]){
     await click('#thi-grid [data-index="'+i+'"]');await wait()
     await controls()
     const count=await page.locator('[data-pick]').count()
     for(let n=1;n<=4;n++){
       await page.keyboard.press('Digit'+n)
       assert.equal(await page.locator('[data-pick][aria-pressed=true]').innerText(),String(Math.min(count,n)))
     }
     await page.keyboard.press('Numpad2')
     assert.equal(await page.locator('[data-pick][aria-pressed=true]').innerText(),'2')
     await screen('cau'+i)
   }
 }
 await page.reload()
 await page.waitForSelector('[data-hang]:enabled')
 assert.equal(await page.locator('#thi-time').count(),0)
 await click('[data-hang=A1]')
 assert.equal(await page.inputValue('#ten-thi'),'')
 await privateCheck()
 await action('home')
 if(w===360||w===1280)for(const h of ['A','B1','B','C','C1','D','D1','D2','BE','C1E','CE','D1E','D2E','DE']){
  await click('[data-hang='+h+']');await action('start');await wait()
  assert.equal(await page.locator('#thi-grid button').count(),({A:25,B1:25,B:30,C1:35,C:40})[h]||45)
  await controls()
  if(h==='D'&&w>=881){
    await click('#thi-grid [data-index="44"]');await wait()
    await controls()
    await page.keyboard.press('ArrowLeft');await wait()
    assert.equal(await page.locator('#thi-grid [aria-current=step]').innerText(),'44')
    await controls()
  }
  const minutes=({A:19,B1:19,B:20,C1:22,C:24})[h]||26
  const [mm,ss]=(await page.innerText('#thi-time')).split(':').map(Number)
  assert(mm*60+ss<=minutes*60&&mm*60+ss>minutes*60-15,h)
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
