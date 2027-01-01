// Điều khiển trang chủ, bài giới thiệu và cửa sổ tư vấn.
(() => {
const modal=document.getElementById('hoi-tuvan')
const tvForm=document.getElementById('tv-form')
const tvInfo=document.getElementById('tv-info')
const note=tvInfo.textContent
document.addEventListener('click',e=>{
 const a=e.target.closest('a[href^="#tu-van"]')
 if(!a)return
 e.preventDefault()
 const article=document.querySelector('section.detail:not([hidden])')
 const selected=a.hash.startsWith('#tu-van-')?a.hash.slice(8):article?.id.slice(4)
 document.getElementById('kh-moi').hidden=true
 document.getElementById('tv-course').value=selected||''
 if(!modal.open)modal.showModal()
 modal.scrollTop=0
})
document.getElementById('tv-close').onclick=()=>modal.close()
modal.addEventListener('close',()=>{tvForm.reset();tvInfo.textContent=note})
modal.addEventListener('click',e=>{if(e.target===modal){const r=modal.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)modal.close()}})
function duLieuTuVan(f){
 const {ten,sdt,khuvuc,khoa,dongy}=f.elements
 const nhuCau=khoa.selectedOptions[0].textContent
 const hang={'a1':'A1','a':'A','tu-dong':'B số tự động','so-san':'B số sàn','c1':'C1'}[khoa.value]||'Chưa rõ, cần tư vấn'
 return {ten:ten.value.trim(),sdt:sdt.value.trim(),khuvuc:khuvuc.value,hang,ghichu:'Tư vấn miễn phí · '+nhuCau,dongy:dongy.checked}
}
// Gửi đúng định dạng của phiếu đăng ký hiện hành. Nhu cầu khác nằm trong ghi chú.
const sendButton=tvForm.querySelector('[type=submit]')
let pending=false
function notify(text){
 tvInfo.textContent=text
 tvInfo.focus()
}
modal.addEventListener('close',()=>{
 if(!pending){sendButton.disabled=false;sendButton.textContent='Nhờ trung tâm gọi lại'}
})
tvForm.addEventListener('submit',async e=>{
 e.preventDefault()
 if(pending || sendButton.disabled)return
 const d=duLieuTuVan(tvForm)
 d.sdt=d.sdt.replace(/[\s.\-]/g,'').replace(/^\+?84/,'0')
 if(d.ten.length<2)return notify('Vui lòng kiểm tra họ tên.')
 if(!/^0\d{9}$/.test(d.sdt))return notify('Vui lòng kiểm tra số điện thoại, ví dụ 0912 345 678.')
 if(!d.dongy || !d.khuvuc)return notify('Bạn chọn khu vực và đồng ý để trung tâm liên hệ.')
 pending=true
 sendButton.disabled=true
 sendButton.textContent='Đang gửi…'
 tvInfo.textContent=''
 const controller=new AbortController()
 const timer=setTimeout(()=>controller.abort(),25000)
 let sent=false
 try{
   const response=await fetch(tvForm.dataset.gui,{
     method:'POST',body:JSON.stringify(d),signal:controller.signal
   })
   const result=await response.json()
   if(!response.ok || result.ok!==true){
     notify(result.loi || 'Chưa gửi được. Bạn thử lại hoặc nhắn Zalo cho trung tâm.')
     return
   }
   sent=true
   tvForm.reset()
   notify('Trung tâm đã nhận yêu cầu và sẽ gọi lại cho bạn.')
 }catch{
   notify('Chưa xác nhận được yêu cầu. Bạn có thể nhắn Zalo hoặc gọi trực tiếp cho trung tâm.')
 }finally{
   clearTimeout(timer)
   pending=false
   sendButton.disabled=sent && modal.open
   sendButton.textContent=sendButton.disabled?'Đã gửi yêu cầu':'Nhờ trung tâm gọi lại'
 }
})

function page(){
 const hash=location.hash.slice(1)
 if(['tu-van','dang-ky','don'].includes(hash)){
    history.replaceState(null,'',location.pathname+location.search)
    document.querySelector('.mau a[href="#tu-van"]').click()
    return
 }
 const home=document.getElementById('trang-chu')
 const d=hash.startsWith('bai-')?document.getElementById(hash):null
 document.querySelectorAll('.detail').forEach(x=>x.hidden=true)
 home.hidden=!!d
 if(d)d.hidden=false
 if(home.hidden)document.getElementById('kh-moi').hidden=true
 const target=document.getElementById(hash)
 const opts={behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'}
 if(target&&target.matches('main>section,.kh-nhom,#chan-trang,.xm-route,.xm-exam')){
   if(target.classList.contains('kh-nhom')&&innerWidth>820)document.getElementById('khoa-hoc').scrollIntoView(opts)
   else target.scrollIntoView(opts)
 }
 else window.scrollTo({top:0,behavior:'instant'})
 if(hash)document.getElementById('kh-moi').hidden=true
}
const routeButton=document.getElementById('lt-open')
const routes=document.getElementById('lt-links')
window.addEventListener('hashchange',page);page()
function mark(){
 const menu=document.querySelector('.mau')
 const active=[...document.querySelectorAll('main>section:not(.m-end)')].filter(el=>el.getBoundingClientRect().top<=menu.offsetHeight+45).pop()
 routeButton.classList.toggle('lt-active',!!active?.classList.contains('lt-area')&&!document.querySelector('main').hidden)
 for(const a of menu.querySelectorAll('a[href^="#"]')){
  if(!document.querySelector('main').hidden&&a.hash==='#'+(active?.id||'trang-chu'))a.setAttribute('aria-current','location')
  else a.removeAttribute('aria-current')
 }
}
mark();window.addEventListener('scroll',mark,{passive:true})
document.querySelector('.mau').addEventListener('click',e=>{if(e.target.closest('a')?.hash===location.hash && location.hash){e.preventDefault();page()}})
const footEl=document.getElementById('chan-trang')
new IntersectionObserver(([entry])=>{
 if(entry.isIntersecting)document.getElementById('kh-moi').hidden=true
}).observe(footEl)
function moiTuVan(){
  const box=document.querySelector('#kh-moi');
  if(!box)return;
  const key='xt-moi-tu-van';
  try{if(sessionStorage.getItem(key))return}catch{}
  const form=tvForm;
  function ban(){
    const rect=form?.getBoundingClientRect();
    return document.hidden || footEl.getBoundingClientRect().top<innerHeight || (rect && rect.bottom>0 && rect.top<innerHeight) ||
      document.querySelector('#mo[aria-expanded=true],#mo-menu[aria-expanded=true],input:focus,textarea:focus,select:focus');
  }
  if(location.hash || modal.open)return;
  const hen=setTimeout(()=>{
    if(!routes.hidden||location.hash||ban()||modal.open||document.querySelector('main').hidden)return;
    box.hidden=false;
    try{sessionStorage.setItem(key,'1')}catch{}
  },7000);
  function dong(){
    clearTimeout(hen);
    box.hidden=true;
  }
  document.addEventListener('click',e=>{
    if(e.target.closest('#kh-moi, #mo, .bar, form, a[href^="#tu-van"], .kh-the'))dong();
  });
  document.addEventListener('keydown',e=>{if(e.key==='Escape')dong()});
  form?.addEventListener('focusin',dong);
  if(form && 'IntersectionObserver' in window){
    new IntersectionObserver(([entry])=>{if(entry.isIntersecting)dong()}).observe(form);
  }
}
moiTuVan();
;(()=>{
 const host=document.querySelector('.dau'),box=host.querySelector('.nen')
 const slides=[...box.querySelectorAll('picture')],dots=[...host.querySelectorAll('.xt-dots button')]
 const btn=host.querySelector('.xt-play'),caption=host.querySelector('.xt-caption')
 const reduce=matchMedia('(prefers-reduced-motion: reduce)')
 const titles=host.querySelectorAll('.xt-headline'),promos=host.querySelectorAll('.xt-promo')
 let index=0,paused=reduce.matches,visible=true,timer=0,down
 function schedule(){
   clearTimeout(timer)
   if(!paused && visible && !document.hidden && !modal.open && !host.closest('main').hidden)
     timer=setTimeout(()=>show(index+1),4000)
 }
 function show(n){
   index=(n+slides.length)%slides.length
   slides.forEach((el,i)=>{
     el.setAttribute('aria-hidden',String(i!==index))
     titles[i].setAttribute('aria-hidden',String(i!==index))
     promos[i].setAttribute('aria-hidden',String(i!==index))
     dots[i].setAttribute('aria-pressed',String(i===index))
   })
   caption.textContent=slides[index].dataset.label
   schedule()
 }
 function toggle(value){
   paused=value
   btn.classList.toggle('stopped',paused)
   btn.title=paused?'Tiếp tục chuyển ảnh':'Tạm dừng chuyển ảnh'
   btn.setAttribute('aria-label',btn.title)
   schedule()
 }
 dots.forEach((dot,i)=>{dot.title=slides[i].dataset.label;dot.onclick=()=>show(i)})
 btn.onclick=()=>toggle(!paused)
 box.addEventListener('pointerdown',e=>{if(e.isPrimary)down=e.clientX})
 box.addEventListener('pointercancel',()=>down=undefined)
 box.addEventListener('pointerup',e=>{
   const delta=e.clientX-down
   down=undefined
   if(Math.abs(delta)>42)show(index+(delta<0?1:-1))
 })
 document.addEventListener('visibilitychange',schedule)
 new IntersectionObserver(([entry])=>{visible=entry.isIntersecting;host.closest('main').classList.toggle('intro-visible',visible);schedule()}).observe(host)
 new MutationObserver(schedule).observe(modal,{attributes:true,attributeFilter:['open']})
 reduce.addEventListener('change',e=>toggle(e.matches))
 toggle(paused)
})()

})()
