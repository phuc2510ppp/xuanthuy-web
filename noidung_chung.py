import pathlib
def anh(ten,mota,to=False):
    from PIL import Image
    w,h=Image.open(pathlib.Path(__file__).parent/f'src/anh/{ten}.webp').size
    return f'<figure><picture><source media="(max-width:760px)" srcset="{{r}}anh/{ten}-nho.webp" width="640" height="{round(640*h/w)}"><img src="{{r}}anh/{ten}.webp" width="{w}" height="{h}" style="max-width:100%;height:auto" alt="{mota}" loading="{'eager' if to else 'lazy'}" decoding="async"></picture><figcaption>{mota}</figcaption></figure>'
def bang(dau,*h): return '<div class="scroll"><table>'+('<thead><tr>'+''.join(f'<th>{x}</th>' for x in dau)+'</tr></thead>' if dau else '')+'<tbody>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in r)+'</tr>' for r in h)+'</tbody></table></div>'
