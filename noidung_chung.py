import pathlib
def anh(ten,mota,to=False):
    from PIL import Image
    w,h=Image.open(pathlib.Path(__file__).parent/f'src/anh/{ten}.webp').size
    return f'<figure><picture><source media="(max-width:760px)" srcset="{{r}}anh/{ten}-nho.webp" width="640" height="{round(640*h/w)}"><img src="{{r}}anh/{ten}.webp" width="{w}" height="{h}" style="max-width:100%;height:auto" alt="{mota}" loading="{'eager' if to else 'lazy'}" decoding="async"></picture><figcaption>{mota}</figcaption></figure>'
def bang(dau,*h): return '<div class="scroll"><table>'+('<thead><tr>'+''.join(f'<th>{x}</th>' for x in dau)+'</tr></thead>' if dau else '')+'<tbody>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in r)+'</tr>' for r in h)+'</tbody></table></div>'



def video_a1(C, moc=False):
    ma=C['youtube_a1']
    if len(ma)!=11 or not all(c.isascii() and (c.isalnum() or c in '_-') for c in ma):
        raise ValueError('Kiểm tra lại mã video YouTube A1')
    url='https://youtu.be/'+ma
    phan=[(9,'Vòng số 8'),(32,'Nửa hình số 3'),(40,'Đường thẳng'),
          (55,'Vạch cản'),(84,'Đường gồ ghề'),(106,'Cách tính điểm')]
    ds=''.join(f'<a href="{url}?t={t}" data-giay="{t}"><time datetime="PT{t}S">{t//60:02d}:{t%60:02d}</time>{ten}</a>' for t,ten in phan)
    return f'''<section class="phim" id="video-a1" aria-label="Video hướng dẫn thi sa hình A1">
    <div class="man-hinh">
      <a class="bia-phim" data-giay="0" href="{url}" aria-label="Phát video 4 bài thi liên hoàn A1, dài 2 phút 14 giây">
        <img src="{{r}}anh/sa-hinh-a1-video.webp" width="960" height="540" alt="" loading="{'eager' if moc else 'lazy'}">
        <span class="phat" aria-hidden="true"><svg viewBox="0 0 32 32" width="32" height="32"><path fill="currentColor" d="M9 5v22l19-11z"/></svg></span>
        <span class="do-dai">2:14</span>
      </a>
      <iframe hidden title="Hướng dẫn thi sa hình xe máy A1 của GPLX Xuân Thủy" data-src="https://www.youtube-nocookie.com/embed/{ma}" referrerpolicy="strict-origin-when-cross-origin" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>
    </div>
    <div class="phim-chu"><span>Video minh họa · GPLX Xuân Thủy</span><a href="{url}" target="_blank" rel="noopener">Xem trên YouTube ↗</a></div>
    {f'<nav class="moc-phim" aria-label="Xem theo từng phần">{ds}</nav>' if moc else ''}
    </section>'''
