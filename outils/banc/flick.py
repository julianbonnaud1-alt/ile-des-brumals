# flick.py serie : carte de scintillement = |i(t) - (i(t-1)+i(t+1))/2| moyenne (un mouvement regulier s'annule, un scintillement reste)
import sys,glob;from PIL import Image,ImageDraw;import numpy as np
for p in sys.argv[1:]:
    F=sorted(glob.glob(f'../out/{p}_0*.jpg'));A=[np.asarray(Image.open(f).convert('L'),dtype=np.float32) for f in F]
    D=np.mean([abs(A[i]-(A[i-1]+A[i+1])/2) for i in range(1,len(A)-1)],0);print(p,len(F),'scint. moyen %.2f'%D.mean(),'p99 %.1f'%np.percentile(D,99),'max %.0f'%D.max())
    Image.fromarray(np.clip(D*8,0,255).astype(np.uint8)).save(f'../out/{p}_flick.png')
    h,w=D.shape;b=40;B=D[:h//b*b,:w//b*b].reshape(h//b,b,w//b,b).mean((1,3));o=np.argsort(-B.ravel())[:6];print('  pires blocs (x,y,val):',[(int(i%B.shape[1])*b,int(i//B.shape[1])*b,round(float(B.ravel()[i]),1)) for i in o])
