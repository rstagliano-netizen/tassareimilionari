# Compone le foto di sfondo dalle schermate del browser (cima + fondo, viewport 1100x992, senza barre).
import glob,sys
from PIL import Image
D=glob.glob('/tmp/claude-tool-results/*/')[0]; OUT='/home/claude/tassareimilionari/gennaio/foto/src/'
g=lambda k:Image.open(glob.glob(D+f'*{k}*')[0]).convert('RGB')
def due(cima,fondo,H,nome):
    a=g(cima).crop((0,0,1085,977)); b=g(fondo).crop((0,0,1085,977))
    im=Image.new('RGB',(1085,H)); im.paste(b,(0,H-977)); im.paste(a,(0,0)); im.save(OUT+nome,quality=94)
def una(k,box,nome): g(k).crop(box).save(OUT+nome,quality=95)
if len(sys.argv)>1: due(sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]); sys.exit()
due('storln','f7403g',1280,'maggiolino.jpg')
due('vm1e1w','ng4nx0',1440,'trumptower.jpg')
due('0q72cf','sussgw',1280,'alcatraz.jpg')
due('pfdh9m','73unwu',1280,'tennis.jpg')
una('wpvx0v',(180,148,855,992),'gatto.jpg')
una('yw9oqr',(200,60,956,992),'davos.jpg')
una('o7q0o7',(190,2,911,990),'ospedale.jpg')
una('aq2a5o',(219,2,881,990),'antonietta.jpg')
una('e8v8bi',(71,17,1029,974),'stanza.jpg')
