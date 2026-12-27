import sys,glob
from PIL import Image
def sheet(files,out,cols=3,w=420,h=300,fit=True):
    r=(len(files)+cols-1)//cols;S=Image.new('RGB',(cols*w,r*h))
    for i,f in enumerate(files):
        im=Image.open(f).convert('RGB')
        k=(max if fit else min)(w/im.width,h/im.height);im=im.resize((max(1,round(im.width*k)),max(1,round(im.height*k))),Image.LANCZOS)
        if fit: x=(im.width-w)//2;y=(im.height-h)//2;im=im.crop((x,y,x+w,y+h))
        S.paste(im,(i%cols*w,i//cols*h))
    S.save(out,quality=90)
if __name__=='__main__':
    o,c,w,h=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);sheet(sys.argv[5:],o,c,w,h)
