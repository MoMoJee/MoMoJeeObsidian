from pathlib import Path
from PIL import Image,ImageDraw,ImageOps
import zipfile,json,io,sys
sys.stdout.reconfigure(encoding='utf-8')
OUT=Path(__file__).resolve().parents[1];G=Path(__file__).resolve().parent
zpath=OUT/'导波光学_阶段考试离线全套_2026-11-04_含零基础套用指南_v2.zip'
with zipfile.ZipFile(zpath) as z:
 top=z.namelist()[0].split('/')[0];questions=json.loads(z.read(top+'/07_原作业21题/原题答案对应清单.json'))
 for ch in ['2','3','4']:
  qs=[q for q in questions if q['id'].startswith(ch+'.')];out=Image.new('RGB',(1600,260*len(qs)),'#e8ecf0');draw=ImageDraw.Draw(out)
  for i,q in enumerate(qs):
   im=Image.open(io.BytesIO(z.read(top+'/'+q['screenshot']))).convert('RGB');im.thumbnail((1500,220));out.paste(im,(60,i*260+32));draw.text((15,i*260+10),'Original '+q['id'],fill='black')
  out.save(G/'排版检查'/('original_ch'+ch+'.jpg'),quality=92)
 dest=OUT/'已解压_零基础版'
 dest.mkdir(exist_ok=False)
 z.extractall(dest)
 print('考场入口：'+str(dest/top/'00_考场入口.html'))
 print('原题索引：'+str(dest/top/'00_原题与答案索引.html'))
 print(z.read(top+'/00_先读我_使用与打印说明.txt').decode('utf-8')[:1500])
