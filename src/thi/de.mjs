// Bốc không hoàn lại. Mỗi hạng có danh sách điểm liệt riêng theo Phụ lục I–III.
export function pools(bank, spec) {
  const ids = spec.bo === 'all' ? Array.from({length:600}, (_,i)=>i+1) : bank[spec.bo]
  const fatal = new Set(bank[spec.bo === 'all' ? 'l' : 'l'+spec.bo])
  const groups = Array.from({length:7},()=>[])
  for(const n of ids) {
    const group = fatal.has(n) ? 1 : n<=180 ? 0 : n<=205 ? 2 :
      n<=263 || (n<=300 && spec.bo==='b1') ? 3 : n<=300 ? 4 : n<=485 ? 5 : 6
    groups[group].push(n)
  }
  return groups
}

export function take(pool, count) {
  if(pool.length<count) throw Error('Thiếu câu hỏi')
  const copy=pool.slice()
  for(let i=0;i<count;i++) {
    const j=i+Math.floor(Math.random()*(copy.length-i))
    ;[copy[i],copy[j]]=[copy[j],copy[i]]
  }
  return copy.slice(0,count)
}

export function draw(groups, quota, previous=[]) {
  const parts=groups.map((pool,i)=>take(pool,quota[i]))
  // Nếu trùng toàn bộ đề vừa làm, đổi một câu trong cùng nhóm.
  if(parts.flat().every(n=>previous.includes(n))) {
    parts[0][0]=take(groups[0].filter(n=>!previous.includes(n)),1)[0]
  }
  const first=take(parts[0].concat(parts[1]),quota[0]+quota[1])
  return first.concat(...parts.slice(2))
}

export function grade(ids, choices, key, fatal, pass) {
  const missed=ids.filter(n=>choices[n]!==key[n])
  const failed=missed.some(n=>fatal.includes(n))
  const score=ids.length-missed.length
  return {score,missed,failed,passed:score>=pass && !failed}
}

export function pick(record, answer) {
  if(!record)return {first:answer,answer,changes:0}
  if(record.answer===answer)return record
  return {first:record.first,answer,changes:record.changes+1}
}

export function changeType(r,key) {
  if(!r.changes)return ''
  if(r.first===r.answer)return 'back'
  if(r.first===key)return 'lost'
  return r.answer===key?'fixed':'other'
}

// Chỉ xét bài vừa làm. Không thay đổi điểm sát hạch hay tiêu chí đạt.
export function feedback(rows, budget, rubric) {
  const limit=budget*rubric.he_so_cham
  const stats=new Map()
  for(const r of rows) {
    const g=stats.get(r.group)||{group:r.group,total:0,correct:0,wrong:0,blank:0,slow:0}
    g.total++
    g[r.status]++
    if(r.ms>limit)g.slow++
    stats.set(r.group,g)
  }
  const groups=[...stats.values()].sort((a,b)=>a.group-b.group)
  for(const g of groups){
    g.answered=g.correct+g.wrong
    g.enough=g.answered>=rubric.so_cau_toi_thieu
    g.weak=g.enough && g.correct/g.answered<rubric.ti_le_dung
  }
  const weak=groups.filter(g=>g.weak).sort((a,b)=>a.correct/a.answered-b.correct/b.answered)
  // Ưu tiên nơi mất nhiều điểm. Tỷ lệ đúng thấp hơn dùng để xếp khi bằng số lỗi.
  const priority=weak.slice().sort((a,b)=>b.wrong-a.wrong).slice(0,2)
  const changed=rows.filter(r=>r.changes>0)
  const slow=rows.filter(r=>r.ms>limit).sort((a,b)=>b.ms-a.ms)
  const mostSlow=Math.max(0,...groups.map(g=>g.slow))
  const slowGroups=groups.filter(g=>mostSlow && g.slow===mostSlow)
  const lost=rows.filter(r=>r.change==='lost').length
  const fixed=rows.filter(r=>r.change==='fixed').length
  const critical=rows.filter(r=>r.group===1 && r.status!=='correct')
  const slowWrong=slow.filter(r=>r.status==='wrong')
  const strengths=groups.filter(g=>g.enough&&!g.wrong&&!g.blank)
  return {groups,weak,priority,changed,slow,slowGroups,slowWrong,strengths,lost,fixed,critical,hesitant:lost>=rubric.so_cau_doi_sai}
}
