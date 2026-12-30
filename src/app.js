{
const $=i=>document.getElementById(i),Z=document.body.dataset.zalo;
const copy=async t=>{try{await navigator.clipboard.writeText(t);return true}catch{return false}};
// Ô soạn tin nhắn ở trang chủ: không gửi, không lưu gì, chỉ chép vào máy khách
if($('hang')){
  const oto=()=>/^(B|C1)/.test($('hang').value);
  const lich=()=>{const d=$('ngay').value,b=$('buoi').value;return d||b?` Muốn đi ${[b,d].filter(Boolean).join(' ')}.`:' Ngày nào đi cũng được.'};
  const ve=()=>{const n=+$('so').value;$('xe').textContent=$('hang').selectedOptions[0].dataset.xe;
    $('seat').innerHTML=oto()?'':[1,2,3].map(i=>`<i class="${i<=n?'f':''}"></i>`).join('')+(n>=3?'Đủ chuyến, xe đón tận nơi':`Còn thiếu ${3-n} người, chúng tôi ghép giúp`);
    $('msg').textContent=`Mình xem trên web, muốn học hạng ${$('hang').value}. Mình ở ${$('kv').value}, đi ${$('so').selectedOptions[0].text}.${lich()} Tư vấn giúp mình nhé.`};
  ['hang','kv','so','ngay','buoi'].forEach(i=>$(i).onchange=ve);ve();
  $('gui').onclick=()=>copy($('msg').textContent).then(ok=>{$('done').textContent=ok?'Đã chép tin nhắn. Trong Zalo, bạn dán vào ô chat rồi gửi.':'Máy không cho chép tự động. Bạn giữ vào tin nhắn ở trên để chép rồi dán vào Zalo.'});
}
// Phiếu đăng ký: gửi thẳng vào bảng tính của trung tâm, trang không giữ bản nào
if($('don')){
  const f=$('don'),nut=f.querySelector('button[type=submit]'),loi=$('loi');
  const bao=(t,o)=>{loi.textContent=t;loi.hidden=!t;f.querySelectorAll('[aria-invalid]').forEach(x=>x.removeAttribute('aria-invalid'));if(o){o.setAttribute('aria-invalid','true');o.focus()}};
  const xd=f.elements.xedon,oxd=$('xedon');xd.onchange=()=>{oxd.hidden=!xd.checked};
  f.onsubmit=async e=>{e.preventDefault();if(nut.disabled)return;
    const d=Object.fromEntries(new FormData(f)),sdt=d.sdt.replace(/[\s.\-]/g,'').replace(/^\+?84/,'0');
    if(!d.hang)return bao('Bạn chọn giúp hạng muốn học.',f.querySelector('[name=hang]'));
    if(d.ten.trim().length<2)return bao('Bạn ghi giúp họ tên.',f.elements.ten);
    if(!/^0\d{9}$/.test(sdt))return bao('Số điện thoại cần đủ 10 số, ví dụ 0912 345 678.',f.elements.sdt);
    if(!f.elements.dongy.checked)return bao('Bạn tích giúp ô đồng ý để trung tâm gọi lại.',f.elements.dongy);
    // Không chọn xe đón: tự đến. Xe máy hẹn chiều Chủ nhật
    if(d.xedon)d.songuoi='Xe đón, '+d.songuoi.toLowerCase();else{d.songuoi='Tự đến';if(oxd.contains(f.elements.ngay))d.ngay=/^A/.test(d.hang)?'Chủ nhật 16h00–16h30':''}delete d.xedon;
    bao('');nut.disabled=true;nut.textContent='Đang gửi…';
    const dung=new AbortController(),hen=setTimeout(()=>dung.abort(),25000);
    try{const k=await(await fetch(f.dataset.gui,{method:'POST',body:JSON.stringify({...d,sdt,dongy:true}),signal:dung.signal})).json();
      if(k.ok){f.hidden=true;f.reset();$('xong').hidden=false;$('xong').focus()}else bao(k.loi||'Chưa gửi được, bạn thử lại giúp.')}
    catch{bao('Chưa chắc đã gửi được, có thể do mạng. Bạn bấm gửi lại hoặc nhắn Zalo 0986 106 999.')}
    clearTimeout(hen);nut.disabled=false;nut.textContent='Gửi đăng ký'};
}
// Lịch thi: làm mờ ngày đã qua
{const d=new Date(),t=`${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,0)}-${String(d.getDate()).padStart(2,0)}`;
document.querySelectorAll('tr[data-d]').forEach(r=>{if(r.dataset.d<t){r.classList.add('qua');r.cells[0].append(' (đã qua)')}})}
// Lọc chuyên mục
if($('cats'))$('cats').onclick=e=>{const b=e.target.closest('button');if(!b)return;const c=b.textContent;$('cats').querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));document.querySelectorAll('#paper [data-c]').forEach(x=>x.hidden=c!=='Tất cả'&&x.dataset.c!==c)};
// Hỏi nhanh: chỉ trả lời bằng nút bấm từ câu hỏi có sẵn
const QA=JSON.parse($('qa').textContent),pan=$('pan'),mo=$('mo');
const add=(t,me)=>{const p=document.createElement('p');p.textContent=t;if(me)p.className='me';$('log').append(p);$('log').scrollTop=1e6};
const chips=a=>$('ch').replaceChildren(...a.map(([t,fn])=>{const b=document.createElement('button');b.type='button';b.textContent=t;b.onclick=()=>{add(t,1);fn()};return b}));
const zalo=t=>{add('Mình soạn sẵn tin nhắn: "'+t+'"');chips([['Hỏi câu khác',menu]]);const a=document.createElement('a');a.className='btn';a.href=Z;a.target='_blank';a.rel='noopener';a.textContent='Chép và mở Zalo';a.onclick=()=>copy(t);$('ch').prepend(a)};
const KV=['Phủ Lý','Duy Tiên, Đồng Văn','Kim Bảng','Thanh Liêm','Bình Lục','Lý Nhân','nơi khác, trong 40 km'];
const xe=()=>{add('Bạn đi mấy người?');chips([['1 người','Mình ghép bạn với nhóm gần đó, đủ 3 người là xe chạy.'],['2 người','Còn thiếu 1 người là đủ chuyến, mình ghép giúp.'],['Từ 3 người','Đủ chuyến rồi, xe đón tận nơi.']].map(([n,r])=>[n,()=>{add(r+' Bạn ở khu nào?');chips(KV.map(k=>[k,()=>{add('Bạn muốn đi ngày nào? Xe chạy tất cả các ngày trong tuần, giờ làm việc 8h–17h.');chips(NG.map((d,i)=>[d,()=>zalo(`Mình xem trên web, muốn đi làm hồ sơ hạng A1. Mình ở ${k}, đi ${n.toLowerCase()}. ${i?'Muốn đi '+d.toLowerCase().replace('chủ','Chủ'):d+''}. Xếp lịch giúp mình nhé.`)]))}]))}]))};
const NG=['Ngày nào cũng được','thứ Bảy','Chủ nhật','Ngày thường'];
const ch=$('ch'),duong=ch.dataset;
const chonLop=nhom=>{
  add(nhom?'Chọn nhóm lớp của bạn. Xe máy học lúc 20h thứ Ba, ô tô lúc 20h thứ Tư.':'Chọn phiếu, điền thông tin rồi bấm Gửi đăng ký. Bạn có thể đăng ký một mình. Chỉ chọn xe đón theo nhóm nếu cần.');
  chips([['Hỏi câu khác',menu]]);
  const ds=nhom?[['Nhóm xe máy',duong.xemay],['Nhóm ô tô',duong.oto]]:[['Đăng ký xe máy',duong.goc+'dang-ky-xe-may/'],['Đăng ký ô tô',duong.goc+'dang-ky-o-to/']];
  ch.prepend(...ds.map(([ten,url])=>{
    const a=document.createElement('a');a.href=url;a.className='btn';a.textContent=ten;
    if(nhom){a.target='_blank';a.rel='noopener'}
    return a;
  }));
  ch.scrollTop=0;
};
const menu=()=>{
  const hoi=QA.map(([q,t])=>[q,()=>{add(t);chips([['Hỏi câu khác',menu],['Hỏi lịch xe đón',xe]])}]);
  chips([['Đăng ký thế nào?',()=>chonLop(false)],['Vào nhóm Zalo lớp',()=>chonLop(true)],...hoi,['Hỏi lịch xe đón',xe]]);
  ch.scrollTop=0;
};
const dong=()=>{pan.hidden=true;mo.setAttribute('aria-expanded',false);mo.classList.remove('mo')};
mo.onclick=()=>{if(!pan.hidden)return dong();pan.hidden=false;mo.setAttribute('aria-expanded',true);mo.classList.add('mo');if(!$('log').children.length){add('Chào bạn, đây là trả lời tự động. Bạn muốn hỏi gì?');menu()}};
addEventListener('keydown',e=>{if(e.key==='Escape'&&!pan.hidden){dong();mo.focus()}});
}

{
  const nut = document.getElementById('mo-menu');
  const muc = document.getElementById('muc');
  const hep = matchMedia('(max-width: 1120px)');
  function menu(mo) {
    nut.hidden = !hep.matches;
    nut.setAttribute('aria-expanded', String(mo));
    muc.hidden = hep.matches && !mo;
  }
  menu(false);
  hep.addEventListener('change', () => menu(false));
  nut.onclick = () => menu(muc.hidden);
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && hep.matches && !muc.hidden) {
      menu(false);
      nut.focus();
    }
  });
  document.addEventListener('click', e => {
    if (hep.matches && !nut.contains(e.target)) menu(false);
  });
  document.addEventListener('focusin', e => {
    if (hep.matches && !e.target.closest('.menu')) menu(false);
  });

  // Tránh che các ô nhập liệu ở cuối màn hình điện thoại.
  const don = document.getElementById('don');
  if (don && 'IntersectionObserver' in window) {
    const theoDoi = new IntersectionObserver(([entry]) => {
      document.body.classList.toggle('dang-dien', entry.isIntersecting);
    }, {threshold: 0});
    theoDoi.observe(don);
  }

  const chon = document.querySelector('.anh-chon');
  if (chon) {
    const anh = document.querySelectorAll('.dau picture');
    const tuChuyen = chon.querySelector('.tu-chuyen');
    const giamChuyenDong = matchMedia('(prefers-reduced-motion: reduce)');
    let i = 0, hen, dung = giamChuyenDong.matches;

    function datHen() {
      clearTimeout(hen);
      if (!dung && !document.hidden) hen = setTimeout(() => xem(1), 5000);
    }
    function xem(buoc) {
      i = (i + buoc + anh.length) % anh.length;
      anh.forEach((a, n) => a.setAttribute('aria-hidden', String(n !== i)));
      chon.querySelector('span').textContent = (i + 1) + ' / ' + anh.length;
      datHen();
    }
    function doiCheDo(tamDung) {
      dung = tamDung;
      tuChuyen.setAttribute('aria-label', dung ? 'Tiếp tục chuyển ảnh' : 'Tạm dừng chuyển ảnh');
      tuChuyen.querySelector('path').setAttribute('d', dung ? 'M7 4l12 8-12 8z' : 'M8 5v14M16 5v14');
      datHen();
    }
    chon.firstElementChild.onclick = () => xem(-1);
    chon.lastElementChild.onclick = () => xem(1);
    tuChuyen.onclick = () => doiCheDo(!dung);
    document.addEventListener('visibilitychange', datHen);
    giamChuyenDong.addEventListener('change', e => doiCheDo(e.matches));
    xem(0);
    doiCheDo(dung);
    chon.hidden = false;
  }
}

// Chỉ kết nối YouTube khi có người chọn phát. Liên kết vẫn dùng được nếu tắt JavaScript.
document.querySelectorAll('.phim').forEach(khoi=>{
  const khung=khoi.querySelector('iframe'), bia=khoi.querySelector('.bia-phim');
  khoi.querySelectorAll('a[data-giay]').forEach(nut=>nut.addEventListener('click',e=>{
    if(e.ctrlKey||e.metaKey||e.altKey||e.shiftKey||e.button!==0) return;
    e.preventDefault();
    const url=new URL(khung.dataset.src);
    url.search=new URLSearchParams({autoplay:'1',playsinline:'1',rel:'0',start:nut.dataset.giay});
    bia.hidden=true;
    khung.hidden=false;
    khung.src=url.href;
    khung.focus({preventScroll:true});
    const bounds=khung.getBoundingClientRect();
    if(bounds.top<75||bounds.bottom>innerHeight) khung.scrollIntoView({block:'center'});
  }));
});

