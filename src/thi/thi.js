const $=s=>document.querySelector(s)
const room=$('#phong-thi'), menu=$('#chon-hang'), ask=$('#xac-nhan-thi'), zoom=$('#xem-cau')
const fmt=sec=>[Math.floor(sec/60),sec%60].map(n=>String(n).padStart(2,'0')).join(':')
const btn=(act,label,cls='')=>`<button data-act="${act}" class="${cls}">${label}</button>`
const row=(...a)=>'<div class="row">'+a.join('')+'</div>'
const note='<p class="small">Đề luyện tập, không phải đề thi chính thức.</p>'
const img=n=>'../thi/'+n+'.webp'
const sum=ns=>ns.reduce((a,b)=>a+b,0)
const label=i=>i===3&&hang==='B1'?'Kỹ thuật và cấu tạo':rules.nhom[i]
let wasHidden=document.hidden
let hang, spec, groups, quota, total, budget, rubric, history=[], storage, stored=true
let ids=[], choices, spent, at, startTime, deadline, last, timer, mode='', practice, review, report, result, stats
let pending, previous={}, loaded=false
function align() {
  room.focus({preventScroll:true})
  room.scrollIntoView({block:'start',behavior:'instant'})
}
function show(markup) {
  room.innerHTML=markup
  room.hidden=false
  menu.hidden=true
  document.body.classList.add('dang-thi')
  align()
}
function home() {
  mode=''
  room.hidden=true
  room.innerHTML=''
  menu.hidden=false
  document.body.classList.remove('dang-thi')
  menu.querySelector('[data-hang="'+hang+'"]').focus({preventScroll:true})
  menu.scrollIntoView({block:'start',behavior:'instant'})
}
function confirmAction(title,text,ok,fn) {
  pending=fn
  ask.querySelector('h3').textContent=title
  ask.querySelector('p').textContent=text
  ask.querySelector('[data-act=yes]').textContent=ok
  ask.showModal()
}
function historyIds(field) {
  const valid=new Set(groups.flat())
  const map=new Map()
  for(const h of history)for(const r of h.rows)if(valid.has(r.id) && (field==='wrong'?r.status==='wrong':r.ms>budget*rubric.he_so_cham))
    map.set(r.id,(map.get(r.id)||0)+1)
  return [...map.keys()].sort((a,b)=>map.get(b)-map.get(a))
}
function select(h) {
  hang=h
  spec=rules.hang[h]
  groups=pools(bank,spec)
  quota=rules.cau_truc[spec.mau]
  total=sum(quota)
  budget=spec.phut*60000/total
  rubric=rules.danh_gia
  storage='xt:thi:2025:v1:'+h
  history=[]
  try {
    const past=JSON.parse(localStorage.getItem(storage)||'[]')
    if(Array.isArray(past))history=past.filter(a=>a && Array.isArray(a.rows)&&a.rows.every(r=>r&&Number.isInteger(r.id)&&Number.isFinite(r.ms))).slice(-rubric.lich_su)
  }catch{stored=false}
  setup()
}
function setup(){
  mode='setup'
  const quick=quota.map((count,i)=>count?btn('group-'+i,label(i)+' · '+groups[i].length):'').join('')
  const n=historyIds('wrong').length, t=historyIds('slow').length
  const old=new Date(Date.now()+7*3600000).toISOString().slice(0,10)>='2027-03-01'
  show(`<div class="thi-head">${btn('home','‹ Chọn hạng khác')}<b>Hạng ${hang}</b></div>
  <div class="thi-cols"><div class="thi-box">
  <h1>Thi thử hạng ${hang}</h1>
  <p class="thi-lead">${total} câu · ${spec.phut} phút · Đạt từ ${spec.dat}/${total}</p>
  <p>Mỗi lần thi, máy chọn một đề mới từ ${sum(groups.map(g=>g.length))} câu. Sai hoặc bỏ trống câu điểm liệt sẽ không đạt.</p>
  ${old?'<p>Đang dùng cấu trúc luyện tập đến 28/02/2027. Chưa cập nhật đề mới.</p>':''}
  <div class="thi-parts">${quota.map((n,i)=>n?`<span>${label(i)} <b>${n}</b></span>`:'').join('')}</div>
  ${btn('start','Bắt đầu thi','btn')}
  <p class="small">Khi hết giờ, bài được chấm tự động. Kết quả chỉ lưu trên trình duyệt này.</p>
  </div><div class="thi-box"><h2>Ôn theo nhóm</h2><p>Ôn tối đa 10 câu mỗi lượt, không giới hạn thời gian.</p><div class="thi-groups">${quick}
  ${n?btn('wrong','Câu từng sai · '+n):''}${t?btn('slow','Câu làm chậm · '+t):''}</div>
  ${history.length?'<p class="small">Đã lưu '+history.length+' đề gần nhất của hạng '+hang+'</p>'+btn('clear','Xóa lịch sử hạng '+hang):''}
  </div></div>${note}`)
}
function begin(list=null) {
  practice=!!list
  ids=list||draw(groups,quota,previous[hang]||history.at(-1)?.rows.map(r=>r.id)||[])
  if(!practice)previous[hang]=ids
  choices={};spent=Object.fromEntries(ids.map(id=>[id,0]))
  at=0;mode='play';review=false
  startTime=last=Date.now()
  deadline=practice?Infinity:startTime+spec.phut*60000
  render()
  clearInterval(timer)
  timer=setInterval(tick,250)
}
function track(now=Date.now()) {
  if(mode!=='play')return
  if(loaded && !wasHidden)spent[ids[at]]+=Math.max(0,Math.min(now,deadline)-last)
  last=now
}
function tick(){
  if(mode!=='play')return
  const now=Date.now()
  track(now)
  if(now>=deadline){finish(true);return}
  const c=$('#thi-time')
  c.textContent=fmt(practice?Math.floor((now-startTime)/1000):Math.ceil((deadline-now)/1000))
  c.classList.toggle('sap-het',deadline-now<60000)
  $('#thi-seconds').textContent=fmt(Math.floor(spent[ids[at]]/1000))
}
function answer(a) {
  if(!loaded||mode!=='play'||a>bank.count[ids[at]])return
  choices[ids[at]]=a
  paint()
}
function paint(){
  const n=ids[at]
  room.querySelectorAll('[data-pick]').forEach(el=>{
    const a=Number(el.dataset.pick)
    el.setAttribute('aria-pressed',choices[n]===a)
    if(review)el.className=a===bank.key[n]?'dung':choices[n]===a?'sai':''
  })
  $('#thi-count').textContent='Đã chọn '+Object.keys(choices).length+'/'+ids.length
  $('#thi-grid').innerHTML=ids.map((id,i)=>{
    const status=!choices[id]?'':review?choices[id]===bank.key[id]?'dung':'sai':'chon'
    const text=review?['Bỏ trống','Đúng','Sai'][!choices[id]?0:status==='dung'?1:2]:choices[id]?'Đã chọn '+choices[id]:'Chưa trả lời'
    return `<button data-index="${i}" aria-label="Câu ${i+1}, ${text}" aria-current="${i===at?'step':'false'}" class="${status}">${i+1}</button>`
  }).join('')
}
function render() {
  const n=ids[at], lastQuestion=at===ids.length-1
  loaded=false
  const back=review?btn('result','Kết quả'):btn('leave','Thoát')
  const submit=review?btn('result','Xem kết quả','btn'):btn('submit',practice?'Chấm bài':'Nộp bài','btn')
  show(`<div class="thi-head">${back}<b>${practice?'Ôn':'Hạng'} ${hang}</b>
  ${review?'<strong>Xem lại</strong>':'<span>'+(practice?'Đã làm':'Còn lại')+' <b id="thi-time" role="timer"></b></span>'}</div>
  <div class="thi-work"><div class="thi-box thi-main">
  <div class="thi-line"><b>Câu ${at+1}/${ids.length}</b><span>Câu này <b id="thi-seconds">${fmt(Math.floor(spent[n]/1000))}</b></span>${btn('zoom','Phóng to')}</div>
  <div class="thi-img"><img id="thi-img" alt="Nội dung câu hỏi số ${n} và các phương án" width="945" height="709"></div>
  <div id="thi-error" hidden>Chưa tải được ảnh. ${btn('reload','Tải lại câu này')}</div>
  <div class="thi-answers" role="group" aria-label="Chọn đáp án">${Array.from({length:bank.count[n]},(_,j)=>'<button disabled data-pick="'+(j+1)+'" aria-label="Đáp án '+(j+1)+'">'+(j+1)+'</button>').join('')}</div>
  ${review?`<p class="thi-note">Mã ${n} · ${groups[1].includes(n)?'Điểm liệt · ':''}${choices[n]?'Bạn chọn '+choices[n]:'Bỏ trống'} · <b>Đáp án đúng ${bank.key[n]}</b></p>`:''}
  <div class="thi-line">${at?btn('prev','‹ Câu trước'):'<span></span>'}${lastQuestion?submit:btn('next','Câu tiếp ›','btn')}</div></div>
  <aside class="thi-box"><h2 id="thi-count"></h2><div id="thi-grid"></div><div class="thi-line">${submit}</div>
  <p class="small">${review?'Xanh lá là đúng, cam là sai. Ô trắng là chưa chọn.':'Chọn số câu để quay lại. Dùng phím 1–4 để chọn và phím mũi tên để chuyển câu.'}</p></aside></div>${note}`)
  paint()
  const pic=$('#thi-img')
  pic.onload=()=>{
    if(!pic.isConnected)return
    last=Date.now();loaded=true
    if(!review)room.querySelectorAll('[data-pick]').forEach(el=>el.disabled=false)
    if(!lastQuestion)new Image().src=img(ids[at+1])
  }
  pic.onerror=()=>{if(pic.isConnected)$('#thi-error').hidden=false}
  pic.src=img(n)
  tick()
}
function finish(timeout=false) {
  if(mode!=='play')return
  track()
  clearInterval(timer)
  if(ask.open)ask.close()
  if(zoom.open)zoom.close()
  pending=null
  mode='result'
  result=grade(ids,choices,bank.key,groups[1],spec.dat)
  const rows=ids.map((id,i)=>({
    id, number:i+1, group:groups.findIndex(g=>g.includes(id)),
    status:!choices[id]?'blank':choices[id]===bank.key[id]?'correct':'wrong',
    answer:choices[id]||0, ms:spent[id]
  }))
  report={schema:1, rubric:rubric.phien_ban, licenseCategory:hang, practice, timeout,
    duration:Math.min(deadline,Date.now())-startTime, score:result.score,
    passed:practice?null:result.passed,failedCritical:result.failed,rows}
  if(!practice) {
    history.push(report)
    history=history.slice(-rubric.lich_su)
    try { localStorage.setItem(storage,JSON.stringify(history));stored=true }catch{ stored=false }
  }
  stats=feedback(rows,history,budget,rubric)
  // Điểm nối nội bộ cho lớp học sau này. Không đăng ký dịch vụ nhận hoặc gửi mạng.
  room.dispatchEvent(new CustomEvent('xuanthuy:ketqua',{detail:JSON.parse(JSON.stringify({report,stats}))}))
  results()
}
function results(){
  mode='result'
  const questions=report.rows
  const blank=questions.filter(r=>r.status==='blank').length
  const wrong=result.missed.length-blank
  const explain=result.failed?'Sai hoặc bỏ trống câu điểm liệt.':''
  const words={correct:'Đúng',wrong:'Sai',blank:'Bỏ trống'}
  const trouble=stats.weak.map(g=>label(g.group)+' ('+g.correct+'/'+(g.total-g.blank)+' câu đã chọn đúng)')
  const rec=blank===questions.length?'Chưa có câu trả lời để nhận xét. Hãy làm lại đề khi bạn sẵn sàng.':trouble.length?'Nên ôn thêm '+trouble.join(', ')+'.':result.missed.length?'Xem lại những câu chưa đúng trước khi sang đề mới.':'Bạn đã trả lời đúng tất cả các câu trong lượt này.'
  const repeat=(a,key)=>a.slice(0,6).map(f=>'mã '+f.id+' ('+f[key]+'/'+f.total+' lần)').join(', ')
  const average=budget*rubric.he_so_cham/1000
  show(`<div class="thi-head">${btn('home','‹ Đổi hạng')}<strong>Hạng ${hang} · ${fmt(Math.floor(report.duration/1000))}</strong></div>
  <div class="thi-box">
  <h1>${practice?'Kết quả ôn tập':result.passed?'Đạt':'Chưa đạt'} · ${result.score}/${ids.length}</h1>
  <p>${report.timeout?'Hết giờ, bài đã được chấm. ':''}${result.score} đúng · ${wrong} sai · ${blank} bỏ trống. ${!practice?explain:''}</p>
  ${row(btn('start','Thi đề khác','btn'),result.missed.length?btn('retry','Làm lại '+result.missed.length+' câu chưa đúng'):'',btn('view','Xem đáp án'),btn('setup','Ôn theo nhóm'))}
  </div>
  <div class="thi-box">
  <h2>Gợi ý ôn tập</h2>
  <p>${rec}</p>
  ${stats.slow.length?'<p>Câu cần nhiều thời gian hơn mức tham khảo ('+average.toFixed(1).replace('.',',')+' giây/câu) · '+stats.slow.map(r=>'câu '+r.number+' ('+Math.round(r.ms/1000)+' giây)').join(', ')+'.</p>':''}
  ${stats.repeatWrong.length?'<p>Hay sai trong '+history.length+' đề gần nhất trên máy này · '+repeat(stats.repeatWrong,'wrong')+'</p>':''}
  ${stats.repeatSlow.length?'<p>Thường làm chậm · '+repeat(stats.repeatSlow,'slow')+'</p>':''}
  ${row(...stats.weak.map(g=>btn('group-'+g.group,'Ôn '+label(g.group).toLowerCase())),stats.slow.length?btn('slow-now','Luyện lại câu chậm'):'')}
  <p class="small">Mốc tham khảo dựa trên thời gian đề chia đều cho số câu. Nhóm có từ ${rubric.so_cau_toi_thieu} câu đã trả lời và đúng dưới ${Math.round(100*rubric.ti_le_dung)}% được gợi ý ôn thêm. Tốc độ không làm thay đổi điểm thi.</p>
  <table><thead><tr><th>Nhóm</th><th>Đúng</th><th>Sai</th><th>Trống</th><th>Chậm</th></tr></thead><tbody>
  ${stats.groups.map(g=>`<tr><td>${label(g.group)}</td><td>${g.correct}/${g.total}</td><td>${g.wrong}</td><td>${g.blank}</td><td>${g.slow}</td></tr>`).join('')}
  </tbody></table></div>
  <div class="thi-box"><h2>Chi tiết từng câu</h2><p class="small">Bấm số câu để xem lại hình và đáp án. Thời gian cộng dồn khi quay lại.</p>
  <table><thead><tr><th>Câu</th><th>Chọn</th><th>Đúng</th><th>Thời gian</th><th>Kết quả</th></tr></thead><tbody>
  ${questions.map(r=>`<tr><td><button data-index="${r.number-1}">${r.number}</button></td><td>${r.answer||'–'}</td><td>${bank.key[r.id]}</td><td>${(r.ms/1000).toFixed(1).replace('.',',')} s</td><td>${words[r.status]}${r.group===1?' · Điểm liệt':''}</td></tr>`).join('')}
  </tbody></table></div>
  ${stored?'':'<p>Trình duyệt chưa cho lưu lịch sử. Bạn vẫn xem được bài này.</p>'}
  <div class="row">${$(spec.bo==='all'?'#dk-oto':'#dk-xm').innerHTML}</div>${note}`)
}
function jump(index){
  if(index<0||index>=ids.length)return
  track()
  if(mode==='result') {review=true;mode='review'}
  at=index
  render()
}
function act(cmd) {
  if(cmd==='cancel'){ask.close();pending=null;return}
  if(cmd==='yes'){ask.close();const f=pending;pending=null;f?.();return}
  if(cmd==='close'){zoom.close();return}
  if(cmd==='home')home()
  else if(cmd==='setup')setup()
  else if(cmd==='start')begin()
  else if(cmd==='prev')jump(at-1)
  else if(cmd==='next')jump(at+1)
  else if(cmd==='reload')jump(at)
  else if(cmd==='view')jump(0)
  else if(cmd==='result')results()
  else if(cmd==='retry')begin(result.missed)
  else if(cmd==='slow-now')begin(stats.slow.map(r=>r.id))
  else if(cmd==='zoom') {
    zoom.querySelector('img').src=img(ids[at])
    zoom.showModal()
    zoom.querySelector('div').scrollLeft=0
  } else if(cmd==='clear')confirmAction('Xóa lịch sử hạng '+hang+'?','Các đề đã làm trên trình duyệt này sẽ bị xóa.','Xóa lịch sử',()=>{
    try{localStorage.removeItem(storage)}catch{}
    delete previous[hang];history=[];setup()
  })
  else if(cmd==='leave')confirmAction('Thoát bài này?','Bài đang làm sẽ không được ghi vào lịch sử.','Thoát bài',()=>{clearInterval(timer);setup()})
  else if(cmd==='submit'){
    const left=ids.length-Object.keys(choices).length
    confirmAction('Nộp bài ngay?',left?'Bạn còn '+left+' câu chưa trả lời. Các câu này không được tính điểm.':'Bạn đã trả lời tất cả các câu.','Nộp bài',()=>finish())
  }
  else if(cmd.startsWith('group-')) {
    const pool=groups[Number(cmd.slice(6))]
    begin(take(pool,Math.min(10,pool.length)))
  } else if(cmd==='wrong'||cmd==='slow')begin(historyIds(cmd).slice(0,10))
}
function expired(){
  if(mode==='play'&&Date.now()>=deadline){finish(true);return true}
  return false
}
$('.onthi').addEventListener('click',e=>{
  if(expired())return
  if(e.target.id==='thi-img')return act('zoom')
  const b=e.target.closest('button')
  if(!b||b.disabled)return
  const d=b.dataset
  if(d.hang)select(d.hang)
  else if(d.pick)answer(+d.pick)
  else if(d.index!=null)jump(+d.index)
  else if(d.act)act(d.act)
})
document.addEventListener('keydown',e=>{
  if(!['play','review'].includes(mode)||e.ctrlKey||e.altKey||e.metaKey||zoom.open||ask.open||expired())return
  if(/^[1-4]$/.test(e.key))answer(+e.key)
  else if(e.key==='ArrowLeft'||e.key==='ArrowRight'){
    e.preventDefault()
    jump(at+(e.key==='ArrowRight'?1:-1))
  }
})
document.addEventListener('visibilitychange',()=>{tick();wasHidden=document.hidden})
window.addEventListener('pageshow',tick)
menu.querySelectorAll('[data-hang]').forEach(el=>el.disabled=false)
$('#tai-de').hidden=true
