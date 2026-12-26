"""Lapidari di gennaio con foto di sfondo libere da diritti (Wikimedia Commons), stesso modello di dicembre."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
import importlib.util
from contenuti import GRAFICHE
sp = importlib.util.spec_from_file_location("foto_dic", ROOT/"dicembre/src/foto.py"); f = importlib.util.module_from_spec(sp); sp.loader.exec_module(f)
f.OUT = ROOT/"gennaio/foto"; SRC = f.OUT/"src"
T = {g["nome"]: g["testo"] for g in GRAFICHE if g["tipo"]=="sanders"}
ITEMS = [
 ("g01_lap_catasto","muro.jpg",.5,0,"bottom_low",0,38,"Foto: F. Lee Corkran / Dod, pubblico dominio"),
 ("g03_lap_trump_furbo","trumptower.jpg",.5,.5,"top_high",0,38,"Foto: EF5 / Wikimedia Commons"),
 ("g05_lap_cento_vite","gatto.jpg",.5,.0,"bottom_low",0,34,"Foto: Alicja Koczaska / Unsplash"),
 ("g06_lap_sinner","tennis.jpg",.5,.5,"top_high",0,42,"Foto: Erwan Hesry / Unsplash"),
 ("g07_lap_davos","davos.jpg",.5,1,"top_high",0,36,"Foto: Dino Reichmuth / Unsplash"),
 ("g08_lap_capone","alcatraz.jpg",.5,0,"bottom_low",0,40,"Foto: Rita Morais / Unsplash"),
 ("g09_lap_uno_su_dieci","ospedale.jpg",.5,1,"top_high",0,42,"Foto: W.carter / Wikimedia Commons"),
 ("g10_lap_mujica","maggiolino.jpg",.0,0,"bottom_low",0,34,"Foto: Scott Umstattd / Unsplash"),
 ("g12_lap_nobel","stoccolma.jpg",.5,0,"bottom_low",150,38,"Foto: Julian Herzog / Wikimedia, CC BY 4.0"),
 ("g13_lap_monolocale","stanza.jpg",.5,0,"bottom_low",0,38,"Foto: John Towner / Unsplash"),
 ("g14_lap_terzo_stato","antonietta.jpg",.5,.02,"bottom_low",0,34,"Élisabeth Vigée Le Brun, 1783"),
]
def main():
    pref = sys.argv[1] if len(sys.argv)>1 else ""
    (f.OUT/"html").mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1350})
        for n,foto,fx,fy,pos,sh,size,cr in ITEMS:
            if not n.startswith(pref): continue
            bg=f.prep_bg(SRC/foto,n,fx,fy,sh); h=f.OUT/"html"/f"{n}.html"
            h.write_text(f.page(bg,T[n],pos,size,cr).replace(".credit{position:absolute;left:20px;bottom:16px",".credit{position:absolute;left:20px;bottom:"+("10px" if "bottom" in pos else "16px")),encoding="utf-8")
            pg.goto(h.as_uri()); pg.wait_for_timeout(300); pg.screenshot(path=str(f.OUT/f"{n}_foto.png")); print("ok",n)
        b.close()
if __name__=="__main__": main()
