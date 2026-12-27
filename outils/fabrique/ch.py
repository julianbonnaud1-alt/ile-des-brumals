# ch.py motif [avant] [après] [max] : cherche un texte exact dans index.html et montre le contexte
import sys
s=open('/home/user/ile-des-brumals/ile-des-brumals/index.html').read();k=sys.argv[1];a,b,m=[int(x) for x in (sys.argv[2:]+['80','200','6'][len(sys.argv)-2:])]
i=-1;n=0
while (i:=s.find(k,i+1))>=0:
    n+=1
    if n<=m:print(f'[{s.count(chr(10),0,i)+1}] '+s[max(0,i-a):i+b].replace('\n',' ⏎ '))
print('total',n)
