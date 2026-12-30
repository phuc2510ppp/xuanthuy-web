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
let hang, spec, groups, quota, total, budget, rubric, nameForResult='', picks={}
let ids=[], choices, spent, at, startTime, deadline, last, timer, mode='', practice, review, report, result, stats
let pending, previous={}, loaded=false
function align() {
  room.focus({preventScroll:true})
  room.scrollIntoView({block:'start',behavior:'instant'})
}
function show(markup) {
  const playing=mode==='play'||mode==='review'
  const stay=playing && room.classList.contains('thi-active') && matchMedia('(min-width:881px)').matches &&
    Math.abs(room.getBoundingClientRect().top-76)<3
  room.classList.toggle('thi-active',playing)
  room.innerHTML=markup
  room.hidden=false
  menu.hidden=true
  document.body.classList.add('dang-thi')
  if(stay)room.focus({preventScroll:true})
  else align()
}
function resetAttempt(){
  clearInterval(timer)
  nameForResult=''
  picks={}
  ids=[]
  choices=spent=report=result=stats=pending=null
  if(ask.open)ask.close()
  if(zoom.open)zoom.close()
}
function home() {
  resetAttempt()
  mode=''
  room.classList.remove('thi-active')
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
function select(h) {
  hang=h
  spec=rules.hang[h]
  groups=pools(bank,spec)
  quota=rules.cau_truc[spec.mau]
  total=sum(quota)
  budget=spec.phut*60000/total
  rubric=rules.danh_gia
  setup()
}
function setup(){
  resetAttempt()
  mode='setup'
  const quick=quota.map((count,i)=>count?btn('group-'+i,label(i)+' · '+groups[i].length):'').join('')
  const old=new Date(Date.now()+7*3600000).toISOString().slice(0,10)>='2027-03-01'
  show(`<div class="thi-head">${btn('home','‹ Chọn hạng khác')}<b>Hạng ${hang}</b></div>
  <div class="thi-cols"><div class="thi-box">
  <h1>Thi thử hạng ${hang}</h1>
  <p class="thi-lead">${total} câu · ${spec.phut} phút · Đạt từ ${spec.dat}/${total}</p>
  <label class="thi-ten" for="ten-thi">Tên của bạn <span>(không bắt buộc)</span></label>
  <input id="ten-thi" type="text" autocomplete="off" spellcheck="false" maxlength="50" placeholder="Nhập tên gọi" aria-describedby="thi-rieng">
  ${btn('start','Bắt đầu làm bài','btn thi-start')}
  <p class="small" id="thi-rieng">Đồng hồ chạy khi bạn bấm bắt đầu. Hết giờ, bài tự nộp. Tên và bài làm chỉ dùng trong lượt này, không lưu hay gửi đi.</p>
  <p>Đề được chọn ngẫu nhiên từ ${sum(groups.map(g=>g.length))} câu. Sai hoặc bỏ trống câu điểm liệt sẽ không đạt.</p>
  ${old?'<p>Đang dùng cấu trúc luyện tập đến 28/02/2027. Chưa cập nhật đề mới.</p>':''}
  <div class="thi-parts">${quota.map((n,i)=>n?`<span>${label(i)} <b>${n}</b></span>`:'').join('')}</div>
  </div><div class="thi-box"><h2>Ôn theo nhóm</h2><p>Ôn tối đa 10 câu mỗi lượt, không giới hạn thời gian.</p><div class="thi-groups">${quick}</div>
  </div></div>${note}`)
}
function begin(list=null) {
  const input=$('#ten-thi')
  if(input)nameForResult=input.value.trim()
  report=result=stats=null
  picks={}
  practice=!!list
  ids=list||draw(groups,quota,previous[hang]||[])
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
  const id=ids[at]
  picks[id]=pick(picks[id],a)
  choices[id]=a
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
  const grid=$('#thi-grid')
  if(!grid.childElementCount)grid.innerHTML=ids.map((_,i)=>`<button data-index="${i}">${i+1}</button>`).join('')
  ids.forEach((id,i)=>{
    const status=!choices[id]?'':review?choices[id]===bank.key[id]?'dung':'sai':'chon'
    const text=review?['Bỏ trống','Đúng','Sai'][!choices[id]?0:status==='dung'?1:2]:choices[id]?'Đã chọn '+choices[id]:'Chưa trả lời'
    const button=grid.children[i]
    button.setAttribute('aria-label',`Câu ${i+1}, ${text}`)
    button.setAttribute('aria-current',i===at?'step':'false')
    button.className=status
  })
}

// Bỏ phần nền trắng dư phía dưới khi tính tỉ lệ hiển thị. Giữ nguyên ảnh nguồn.
const ratios=new Map()
function fitCard(pic,n){
  if(!ratios.has(n)){
    const w=pic.naturalWidth,h=pic.naturalHeight
    let bottom=h
    try{
      const canvas=document.createElement('canvas')
      canvas.width=w
      canvas.height=h
      const ctx=canvas.getContext('2d')
      ctx.drawImage(pic,0,0)
      const pixels=ctx.getImageData(0,0,w,h).data
      for(let i=pixels.length-4;i>=0;i-=4){
        if(Math.min(pixels[i],pixels[i+1],pixels[i+2])<232){
          bottom=Math.min(h,Math.floor(i/(4*w))+20)
          break
        }
      }
    }catch{ /* Nếu trình duyệt chặn, dùng toàn bộ ảnh. */ }
    ratios.set(n,w/bottom)
  }
  pic.parentElement.style.setProperty('--ti-le',ratios.get(n))
}
function render() {
  const scroll=$('#thi-grid')?.scrollTop||0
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
  ${review?`<p class="thi-note">Mã ${n} · ${groups[1].includes(n)?'Điểm liệt · ':''}${choices[n]?'Bạn chọn '+choices[n]:'Bỏ trống'} · <b>Đáp án đúng ${bank.key[n]}</b></p>`:''}
  <div class="thi-controls">
  <button data-act="prev" aria-label="Câu trước" ${at?'':'disabled'}>‹ <span>Câu trước</span></button>
  <div class="thi-answers" role="group" aria-label="Chọn đáp án">${Array.from({length:bank.count[n]},(_,j)=>'<button disabled data-pick="'+(j+1)+'" aria-label="Đáp án '+(j+1)+'">'+(j+1)+'</button>').join('')}</div>
  ${lastQuestion?submit:'<button class="btn" data-act="next" aria-label="Câu sau"><span>Câu sau</span> ›</button>'}
  </div></div>
  <aside class="thi-box"><h2 id="thi-count"></h2><div id="thi-grid"></div><div class="thi-line">${submit}</div>
  <p class="small">${review?'Xanh lá là đúng, cam là sai. Ô chưa tô là câu bỏ trống.':'Phím 1–4 chọn đáp án · ← → chuyển câu.'}</p></aside></div>${note}`)
  paint()
  const grid=$('#thi-grid')
  if(grid.scrollHeight>grid.clientHeight){
    grid.scrollTop=scroll
    const current=grid.children[at].getBoundingClientRect(), box=grid.getBoundingClientRect()
    if(current.top<box.top+4)grid.scrollTop+=current.top-box.top-4
    else if(current.bottom>box.bottom-4)grid.scrollTop+=current.bottom-box.bottom+4
  }
  const pic=$('#thi-img')
  pic.onload=()=>{
    if(!pic.isConnected)return
    fitCard(pic,n)
    last=Date.now();loaded=true
    if(!review)room.querySelectorAll('[data-pick]').forEach(el=>el.disabled=false)
    if(!lastQuestion)new Image().src=img(ids[at+1])
  }
  pic.onerror=()=>{
    if(!pic.isConnected)return
    pic.parentElement.hidden=true
    $('#thi-error').hidden=false
  }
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
    first:picks[id]?.first||0,answer:choices[id]||0,changes:picks[id]?.changes||0,
    change:picks[id]?changeType(picks[id],bank.key[id]):'',ms:spent[id]
  }))
  report={schema:2, rubric:rubric.phien_ban, licenseCategory:hang, practice, timeout,
    duration:Math.min(deadline,Date.now())-startTime, score:result.score,
    passed:practice?null:result.passed,failedCritical:result.failed,rows}
  // Điểm nối với khung nhận xét theo lớp. Tên không nằm trong dữ liệu chấm.
  stats=feedback(rows,budget,rubric)
  results()
}
const tips=[
  'Gạch ra những từ như “được phép”, “bị cấm” hoặc “phải” rồi đối chiếu từng phương án.',
  'Ôn lại các tình huống mất an toàn nghiêm trọng.',
  'Xem lại cách ứng xử trong tình huống này và cân nhắc ảnh hưởng đến người đi đường.',
  'Tách từng thao tác lái xe và ôn theo thứ tự.',
  'Đối chiếu tên từng bộ phận với công dụng của nó.',
  'So hình dáng, màu viền và ký hiệu của các biển dễ nhầm. Thử gọi tên từng biển trước khi nhìn đáp án.',
  'Quan sát biển báo và hướng đi của từng xe. Thử tự xếp thứ tự xe đi rồi mới đối chiếu đáp án.'
]
function seeQuestion(r){
  return `<button class="thi-link" data-index="${r.number-1}" aria-label="Xem lại câu ${r.number}">Câu ${r.number}</button>`
}
function shortReview(g){
  const rows=report.rows.filter(r=>r.group===g.group)
  const r=rows[0]
  if(g.total===1){
    const link=seeQuestion(r)
    if(g.blank)return link+' còn trống. '+(g.group===1?'Ưu tiên làm lại câu điểm liệt.':'Thử làm lại câu này.')
    if(g.correct)return link+(g.group===1?' · Bạn đã xử lý đúng câu điểm liệt.':' · Bạn đã chọn đúng đáp án '+r.answer+'.')
    const advice=g.group===1?'Ôn lại '+groups[1].length+' câu điểm liệt của hạng '+hang+'.':tips[g.group]
    return link+' · Bạn chọn '+r.answer+', đáp án đúng là '+bank.key[r.id]+'. '+advice
  }
  if(!g.answered)return 'Bạn chưa chọn đáp án nào trong phần này.'
  const firstWrong=rows.find(q=>q.status==='wrong')
  const ratio=Math.round(g.correct*100/g.answered)+'% đúng trong '+g.answered+' câu đã chọn.'
  if(!g.enough)return firstWrong?seeQuestion(firstWrong)+' · '+tips[g.group]:'Bạn đã trả lời đúng '+g.correct+' câu đã chọn.'
  if(!g.wrong)return g.blank?ratio:'Bạn trả lời đúng cả '+g.total+' câu.'
  return ratio+' '+(g.group===1?'Ưu tiên xem lại câu điểm liệt.':!practice&&stats.priority.includes(g)?'Xem lại':tips[g.group])+' '+seeQuestion(firstWrong)
}
function remarks(questions,blank,wrong){
  const parts=[]
  const critical=stats.critical
  if(critical.length){
    const r=critical[0]
    parts.push(`<p class="thi-crit"><b>${critical.length===1?'Câu điểm liệt cần xem trước':critical.length+' câu điểm liệt chưa đúng'}.</b> ${seeQuestion(r)} · Bạn ${r.answer?'chọn '+r.answer:'bỏ trống'}, đáp án đúng là ${bank.key[r.id]}. ${!practice&&result.score>=spec.dat?'Bạn đã đủ điểm nhưng chưa đạt vì câu này.':''}</p>`)
  }
  if(blank===questions.length){
    parts.push('<p>Bạn chưa chọn đáp án nào. Hãy thử làm từng nhóm không giới hạn thời gian trước khi thi lại.</p>')
    return parts.join('')
  }
  if(!result.missed.length)parts.push('<p><b>Chúc mừng bạn!</b> Bạn đã trả lời đúng toàn bộ '+questions.length+' câu.</p>')
  else{
    if(!practice){
      const gap=spec.dat-result.score
      if(gap>0)parts.push(`<p>Hạng ${hang} cần ${spec.dat}/${ids.length} câu đúng. Bạn còn thiếu <b>${gap} câu</b> để đủ điểm${critical.length?', trong đó phải sửa đúng câu điểm liệt':''}.</p>`)
      else if(result.passed)parts.push(`<p><b>Chúc mừng bạn đã đạt!</b> Bạn ${gap===0?'vừa đủ':'vượt '+(-gap)+' câu so với'} mức ${spec.dat}/${ids.length} của hạng ${hang} và đã làm đúng câu điểm liệt.</p>`)
    }
    if(stats.strengths.length)parts.push('<p><b>Phần làm tốt</b> · '+stats.strengths.map(g=>label(g.group)+' đúng '+g.correct+'/'+g.total).join(', ')+'.</p>')
    if(blank)parts.push(`<p>Bạn còn ${blank} câu trống. ${report.timeout?'Nếu một câu mất quá nhiều thời gian, hãy chuyển sang câu kế tiếp và quay lại sau.':'Trước khi nộp, hãy dò lại các ô chưa chọn trong bảng số câu.'}</p>`)
    if(stats.priority.length && !practice){
      const lost=stats.priority.reduce((sum,g)=>sum+g.wrong,0)
      const names=stats.priority.map(g=>label(g.group)).join(' và ')
      parts.push(`<p><b>${names}</b> chiếm ${lost}/${wrong} câu sai. ${critical.length?'Sau khi ôn câu điểm liệt, hãy':'Hãy'} luyện lại theo thứ tự sau.</p>`)
      const focus=stats.priority.map(g=>`<div><b>${label(g.group)} · Sai ${g.wrong}/${g.answered} câu đã chọn</b><p>${tips[g.group]}</p>${btn('fix-'+g.group,'Làm lại '+g.wrong+' câu sai phần '+label(g.group).toLowerCase())}</div>`)
      parts.push('<div class="thi-focus">'+focus.join('')+'</div>')
    }else if(wrong&&!critical.length&&!practice){
      const r=questions.find(q=>q.status==='wrong')
      parts.push('<p>Hãy bắt đầu với '+seeQuestion(r)+' ('+label(r.group).toLowerCase()+'). '+tips[r.group]+'</p>')
    }
  }
  if(stats.changed.length){
    const lost=questions.filter(r=>r.change==='lost')
    const note=stats.hesitant?'Bạn hay phân vân, chỉ đổi khi thấy rõ mình đọc nhầm.':lost.length?'Hãy đọc lại điều kiện trong câu hỏi trước khi đổi.':''
    const lines=[`Bạn đổi đáp án ở ${stats.changed.length} câu.`]
    if(stats.fixed)lines.push(`Bạn đã sửa đúng ${stats.fixed} câu.`)
    if(lost.length)lines.push(`${lost.length} câu đổi từ đúng sang sai, gồm ${lost.slice(0,3).map(seeQuestion).join(', ')}${lost.length>3?'…':''}.`)
    parts.push('<p><b>Khi đổi đáp án</b> · '+lines.join(' ')+' '+note+'</p>')
  }
  if(stats.slow.length){
    const r=stats.slowWrong[0]||stats.slow[0]
    const hint=stats.slowWrong.length?`Bạn vẫn chọn sai ${stats.slowWrong.length} trong số đó. Hãy xem lại`:'Bạn dành nhiều thời gian nhất cho'
    parts.push(`<p><b>Nhịp làm bài</b> · ${stats.slow.length} câu vượt mốc ${seconds(budget*rubric.he_so_cham)} giây/câu. ${hint} ${seeQuestion(r)} (${label(r.group).toLowerCase()}, ${seconds(r.ms)} giây).</p>`)
  }
  return parts.join('')
}
const seconds=ms=>(ms/1000).toFixed(1).replace('.',',')
const changes={lost:'Đúng → sai',fixed:'Sai → đúng',other:'Sai → sai khác',back:'Về lựa chọn đầu'}
function results(){
  mode='result'
  const questions=report.rows
  const blank=questions.filter(r=>r.status==='blank').length
  const wrong=result.missed.length-blank
  const words={correct:'Đúng',wrong:'Sai',blank:'Bỏ trống'}
  const limit=budget*rubric.he_so_cham
  show(`<div class="thi-head">${btn('home','‹ Đổi hạng')}<strong>Hạng ${hang} · ${fmt(Math.floor(report.duration/1000))}</strong></div>
  <div class="thi-box thi-kq">
  <h1>${practice?'Kết quả ôn tập':result.passed?'Đạt':'Chưa đạt'} · ${result.score}/${ids.length}</h1>
  ${report.timeout?'<p>Hết giờ, bài đã được chấm.</p>':''}
  <div class="thi-score"><span><b>${result.score}</b>Đúng</span><span><b>${wrong}</b>Sai</span><span><b>${blank}</b>Bỏ trống</span></div>
  <h2>Nhận xét <bdi id="thi-ten-kq"></bdi></h2>
  ${remarks(questions,blank,wrong)}
  <table aria-label="Tổng quan từng phần"><thead><tr><th>Phần</th><th>Đúng</th><th>Sai</th><th>Trống</th><th>Chậm</th></tr></thead><tbody>
  ${stats.groups.map(g=>`<tr><td><b>${label(g.group)}</b><small>${shortReview(g)}</small></td><td>${g.correct}</td><td>${g.wrong}</td><td>${g.blank}</td><td>${g.slow}</td></tr>`).join('')}
  </tbody></table>
  <details><summary>Cách đọc bảng nhận xét</summary><p>Chỉ xét lượt này. Với ít hơn ${rubric.so_cau_toi_thieu} câu đã trả lời, nhận xét chỉ nói về từng câu. Từ ${rubric.so_cau_toi_thieu} câu, bảng mới đánh giá cả phần. Khi đó, nếu đúng dưới ${Math.round(100*rubric.ti_le_dung)}% số câu đã trả lời, bạn nên ôn thêm phần đó. Câu trống không dùng để đánh giá phần yếu. Hai phần cần ôn có nhiều câu sai nhất được ưu tiên.</p><p>Chậm là khi xem một câu quá ${seconds(limit)} giây, tính theo thời gian đề chia đều cho số câu. Thời gian và số lần đổi đáp án không làm thay đổi điểm.</p></details>
  ${row(btn('start','Thi đề khác','btn'),result.missed.length?btn('retry','Làm lại '+result.missed.length+' câu chưa đúng'):'',btn('view','Xem đáp án'),btn('setup','Ôn theo nhóm'),
  ...stats.weak.map(g=>btn('group-'+g.group,'Ôn '+label(g.group).toLowerCase())),stats.slow.length?btn('slow-now','Luyện lại câu chậm'):'')}
  </div>
  ${$('#lop-gplx').innerHTML}
  <div class="thi-box thi-ct"><h2>Chi tiết từng câu</h2><p class="small">Bấm số câu để xem hình. Cột chọn ghi đáp án đầu → cuối nếu bạn đổi ý. Thời gian được cộng dồn khi quay lại.</p>
  <table><thead><tr><th>Câu</th><th>Chọn</th><th>Đúng</th><th>Giây</th><th>Kết quả</th></tr></thead><tbody>
  ${questions.map(r=>`<tr><td><button data-index="${r.number-1}" aria-label="Xem câu ${r.number}">${r.number}</button></td><td>${r.changes?r.first+' → '+r.answer+'<small>Đổi '+r.changes+' lần</small>':r.answer||'–'}</td><td>${bank.key[r.id]}</td><td>${seconds(r.ms)}${r.ms>limit?'<small>Chậm</small>':''}</td><td>${words[r.status]}${r.group===1?' · Điểm liệt':''}${r.change?'<small>'+changes[r.change]+'</small>':''}</td></tr>`).join('')}
  </tbody></table></div>
  <div class="row">${$(spec.bo==='all'?'#dk-oto':'#dk-xm').innerHTML}</div>${note}`)
  if(nameForResult)$('#thi-ten-kq').textContent='cho '+nameForResult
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
  }
  else if(cmd==='leave')confirmAction('Thoát bài này?','Nếu thoát, bạn sẽ mất bài đang làm.','Thoát bài',()=>{clearInterval(timer);setup()})
  else if(cmd==='submit'){
    const left=ids.length-Object.keys(choices).length
    confirmAction('Nộp bài ngay?',left?'Bạn còn '+left+' câu chưa trả lời. Các câu này không được tính điểm.':'Bạn đã trả lời tất cả các câu.','Nộp bài',()=>finish())
  }
  else if(cmd.startsWith('fix-') && mode==='result'){
    const group=Number(cmd.slice(4))
    const retry=report.rows.filter(r=>r.group===group&&r.status==='wrong')
    if(retry.length)begin(retry.map(r=>r.id))
  }
  else if(cmd.startsWith('group-')) {
    const pool=groups[Number(cmd.slice(6))]
    begin(take(pool,Math.min(10,pool.length)))
  }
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
  if(mode==='setup' && e.target.id==='ten-thi' && e.key==='Enter' && !e.isComposing){
    e.preventDefault()
    begin()
    return
  }
  if(!['play','review'].includes(mode)||e.ctrlKey||e.altKey||e.metaKey||zoom.open||ask.open||expired())return
  if(e.isComposing||e.shiftKey||e.target.closest?.('input,textarea,select,[contenteditable]'))return
  const digit=/^[1-4]$/.test(e.key)?e.key:/^(Digit|Numpad)[1-4]$/.test(e.code)?e.code.slice(-1):''
  if(digit && mode==='play'){
    e.preventDefault()
    answer(+digit)
  }
  else if(e.key==='ArrowLeft'||e.key==='ArrowRight'){
    e.preventDefault()
    jump(at+(e.key==='ArrowRight'?1:-1))
  }
})
document.addEventListener('visibilitychange',()=>{tick();wasHidden=document.hidden})
window.addEventListener('pagehide',()=>{
  previous={}
  if(mode)home()
})
window.addEventListener('pageshow',()=>{wasHidden=document.hidden;tick()})
menu.querySelectorAll('[data-hang]').forEach(el=>el.disabled=false)
$('#tai-de').hidden=true
