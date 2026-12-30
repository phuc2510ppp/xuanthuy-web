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

// Chỉ nhận xét bài làm. Không thay đổi điểm sát hạch hay tiêu chí đạt.
export function feedback(rows, history, budget, rubric) {
  const slowLimit = budget*rubric.he_so_cham
  const stats = new Map(), freq = new Map()
  for(const r of rows) {
    const s=stats.get(r.group)||{group:r.group,total:0,correct:0,wrong:0,blank:0,ms:0,slow:0}
    s.total++
    s[r.status]++
    s.ms+=r.ms
    if(r.ms>slowLimit) s.slow++
    stats.set(r.group,s)
  }
  const groups=[...stats.values()].sort((a,b)=>a.group-b.group)
  const weak=groups.filter(g=>g.total-g.blank>=rubric.so_cau_toi_thieu && g.correct/(g.total-g.blank)<rubric.ti_le_dung)
  const slow=rows.filter(r=>r.ms>slowLimit).sort((a,b)=>b.ms-a.ms)
  for(const report of history) for(const r of report.rows) {
    const f=freq.get(r.id)||{id:r.id,wrong:0,slow:0,total:0}
    f.total++
    if(r.status==='wrong')f.wrong++
    if(r.ms>slowLimit)f.slow++
    freq.set(r.id,f)
  }
  const repeats=field=>[...freq.values()].filter(f=>f[field]>=rubric.so_lan_lap).sort((a,b)=>b[field]-a[field])
  return {groups,weak,slow,repeatWrong:repeats('wrong'),repeatSlow:repeats('slow')}
}
