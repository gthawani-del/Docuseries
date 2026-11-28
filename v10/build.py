import json, subprocess as sp, pathlib, html
p=pathlib.Path('assets/15276542114')
titles=['Three investigations','August 1945','Taihoku','The announcement','1956','A dissenting voice','1974','2005','The response','Other theories','The official position','The disappearance']
starts=[0,8.192375,18.279125,25.271375,32.858125,43.292625,48.571125,52.960375,61.53775,65.21825,74.209625,83.56175,90]
words=json.loads((p/'words.json').read_text())
print(str(words)[:1800])
sp.run(['pdftoppm','-f','1','-l','1','-scale-to','1600','-png','assets/15277146760/transfer.pdf','assets/letter'],check=True)
parts=[]
for i,title in enumerate(titles):
 d=starts[i+1]-starts[i]
 src='assets/15277096254/'+('singapore.jpg' if i%2==0 else 'tokyo.jpg')
 if i in [4,6,7,8]:src='assets/letter-01.png'
 if not pathlib.Path(src).exists() and i in [4,6,7,8]:src=str(next(pathlib.Path('assets').glob('letter-*.png')))
 visual='<canvas id="air%d"></canvas>'%i if i in [2,11] else '<img src="%s">'%src
 label='Illustrative aircraft reconstruction' if i in [2,11] else ('Government correspondence • later archival context' if i in [4,6,7,8] else 'Archival photograph')
 parts.append(f'<section class="clip shot" id="s{i}" data-start="{starts[i]}" data-duration="{d}" data-track-index="0"><div class="world">{visual}</div><div class="shade"></div><header><small>{label}</small><h1>{title}</h1></header></section>')
 parts.append(f'<audio class="clip" id="voice{i}" src="{p}/v{i}.mp3" data-start="{starts[i]}" data-duration="{min(d-.1,float(sp.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(p/f"v{i}.mp3")])))}" data-track-index="2"></audio>')
# Accept segment-indexed lists or dictionaries; fail explicitly if unsupported.
if isinstance(words,dict): words=words.get('segments',words.get('words',words))
if isinstance(words,dict): words=[words.get(str(i),words.get(f'v{i}',[])) for i in range(12)]
for i,seg in enumerate(words):
 if i>=12:break
 if isinstance(seg,dict):seg=seg.get('words',[])
 if not isinstance(seg,list):continue
 for j in range(0,len(seg),5):
  g=[dict(text=w[0],start=w[1],end=w[2]) if isinstance(w,list) else w for w in seg[j:j+5]]
  def val(w,k):return w.get(k,w.get(k.capitalize(),0))
  def sec(w,k):
   if k in w:return float(w[k])
   return float(w.get('offset',w.get('Offset',0)))/1e7+(float(w.get('duration',w.get('Duration',0)))/1e7 if k=='end' else 0)
  t=starts[i]+sec(g[0],'start'); e=min(starts[i+1],starts[i]+sec(g[-1],'end'))
  if e>t:parts.append(f'<div class="clip cap" id="c{i}_{j}" data-start="{t}" data-duration="{e-t}" data-track-index="1">{html.escape(" ".join(str(w.get("text",w.get("word",w.get("Text","")))) for w in g))}</div>')
if not any('class="clip cap"' in x for x in parts):raise ValueError('Caption metadata format not recognized')
pathlib.Path('index.html').write_text('''<!doctype html><html><head><style>body{margin:0;background:#111;color:#f1e4cc}#film{position:relative;width:1080px;height:1920px;overflow:hidden}.clip{position:absolute}.shot,.world,.shade{inset:0;position:absolute;overflow:hidden}.world{background:linear-gradient(#263e51,#b6a68a)}img,canvas{width:100%;height:100%;object-fit:cover}.shade{background:linear-gradient(#111b,transparent 45%,#1119)}header{position:absolute;top:140px;left:80px;right:80px}h1{font:100px Georgia}small{font:28px Arial}.cap{z-index:10;top:1150px;left:80px;right:80px;text-align:center;font:bold 52px Arial;text-shadow:0 3px 8px black;background:#111b;padding:20px}</style></head><body><div id="film" data-composition-id="netaji" data-width="1080" data-height="1920" data-duration="90">'''+''.join(parts)+'''</div><script src="gsap.min.js"></script><script src="bundle.js"></script></body></html>''')
