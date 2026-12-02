"""python -I -X utf8 linkpage/add_product.py --key tyeso --name "ชื่อ" --tag "ของใช้ในครัว" --item 19093064048 [--img path.jpg|--url imgurl]
เพิ่มสินค้าไว้บนสุดของ products.json (รูป crop สี่เหลี่ยม 480px) แล้ว git commit+push ขึ้น GitHub Pages"""
import argparse, json, io, subprocess, urllib.request
from pathlib import Path
from PIL import Image
D=Path(__file__).parent
a=argparse.ArgumentParser();a.add_argument('--key');a.add_argument('--name');a.add_argument('--tag');a.add_argument('--item')
a.add_argument('--img');a.add_argument('--url');x=a.parse_args()
links=json.load(open(D.parent/'page_deals/data/links.json',encoding='utf8'))
im=Image.open(x.img) if x.img else Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(x.url,headers={'User-Agent':'Mozilla/5.0'})).read()))
im=im.convert('RGB');w,h=im.size;m=min(w,h);im.crop(((w-m)//2,(h-m)//2,(w-m)//2+m,(h-m)//2+m)).resize((480,480)).save(D/f'img/{x.key}.jpg',quality=84)
P=json.load(open(D/'products.json',encoding='utf8'));P=[p for p in P if p['img']!=f'img/{x.key}.jpg']
P.insert(0,{'name':x.name,'img':f'img/{x.key}.jpg','url':links[x.item],'tag':x.tag})
json.dump(P,open(D/'products.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
for c in (['add','-A'],['commit','-qm','add '+x.key],['push','-q']):subprocess.run(['git','-C',str(D)]+c,check=True)
print('pushed',len(P))
