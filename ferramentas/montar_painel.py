"""Monta o painel de carreira. Uso:
   python montar_painel.py carreira_ATH_0099.json pasta_das_fotos
A pasta deve ter T1, T3, T6 e T10 em .png, .jpg ou .webp. Requer: pip install pillow"""
import json,sys,re,pathlib
from PIL import Image,ImageDraw,ImageFont,ImageOps

def fonte(tam):
    for f in ("arialbd.ttf","DejaVuSans-Bold.ttf","/System/Library/Fonts/Supplemental/Arial Bold.ttf"):
        try: return ImageFont.truetype(f,tam)
        except OSError: pass
    return ImageFont.load_default(tam)

dados=json.load(open(sys.argv[1],encoding="utf-8"))
pasta=pathlib.Path(sys.argv[2])
W,H,TOPO,VAO=600,800,120,8
seasons=dados["seasons"]
painel=Image.new("RGB",(len(seasons)*W+(len(seasons)-1)*VAO,H+TOPO),"white")
d=ImageDraw.Draw(painel)
for i,s in enumerate(seasons):
    achados=[p for p in (pasta/f"{s['season']}{e}" for e in (".png",".jpg",".jpeg",".webp")) if p.exists()]
    if not achados: sys.exit(f"Falta a foto de {s['season']} em {pasta}")
    x=i*(W+VAO)
    foto=ImageOps.exif_transpose(Image.open(achados[0])).convert("RGB")
    painel.paste(ImageOps.fit(foto,(W,H),centering=(0.5,0.4)),(x,TOPO))
    d.rectangle([x,0,x+W-1,TOPO-1],fill="#0b2117")
    m=re.match(r"(.+?)\s*\((.+)\)",s["label"])
    titulo,sub=(m[1],m[2].replace(" - "," · ")) if m else (s["label"],"")
    d.text((x+W/2,45),titulo.upper(),font=fonte(44),fill="white",anchor="mm")
    d.text((x+W/2,92),sub.upper(),font=fonte(28),fill="#ffd166",anchor="mm")
saida=f"painel_{dados['identity_lock']['player_id']}.webp"
painel.save(saida,quality=92)
print("Salvo:",saida,painel.size)
