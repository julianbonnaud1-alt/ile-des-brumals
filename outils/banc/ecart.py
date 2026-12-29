import sys,numpy as np,glob,re
from PIL import Image
for pre in sys.argv[1:]:
    f=sorted(glob.glob(pre+'_[0-9]*.jpg'),key=lambda x:int(re.findall(r'_(\d+)\.jpg',x)[0]))
    I=[np.asarray(Image.open(x).convert('L'),float) for x in f]
    if len(I)<2: print(pre,'rien');continue
    D=[abs(a-b) for a,b in zip(I,I[1:])];m=np.mean(D,0)
    print(pre,len(f),'moyen %.2f'%m.mean(),'>6: %.2f%%'%((m>6).mean()*100),'>15: %.2f%%'%((m>15).mean()*100))
    Image.fromarray(np.clip(m*8,0,255).astype('uint8')).save(pre+'_ecart.png')
