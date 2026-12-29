/* machine simulée : le temps d'image dépend de la définition et de l'herbe */
(()=>{const R=[];qm=2;menu=null;const sim=(nom,cout,T)=>{eqI=false;lvD=0;eG=0;wT=15;trY=99;good=mou=slow=0;qcap=1;setQ();let ch=0,l='',lent=0,t=0,H=[];while(t<T){const ms=max(16.7,cout(t,cv.width,q_,eG)*(.97+.06*random()));adapt(ms/1000);t+=ms/1000;if(ms>19.3)lent+=ms/1000;const n=[cv.width,q_.toFixed(2),eG,lvD].join(' ');if(n!==l){l=n;ch++;H.push(round(t)+'s '+n)}}R.push([nom,'changements',ch,'secondes lentes',round(lent),'fin',l,H.slice(0,14).join(' ; ')])};
const px=(w,q)=>w*q*w*q*.5625/1e6,ca=w=>w*w*.5625/1e6;
sim('passage lent puis rapide',(t,w,q,g)=>t<20?24:12,300);
sim('limite 1 : 9+15*px+3*ca-g',(t,w,q,g)=>9+15*px(w,q)+3*ca(w)-g*.6,400);
sim('trop lente',(t,w,q,g)=>18+15*px(w,q)+3*ca(w)-g*.6,200);
sim('rapide',(t,w,q,g)=>5+4*px(w,q)+1*ca(w),300);return JSON.stringify(R)})()
