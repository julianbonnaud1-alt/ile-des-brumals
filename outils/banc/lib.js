window.__shot=async a=>{const ev=window.__ev;window.__a=a;
 /* nd : cadre un objet du decor : type, ni = rang, nr = recul, na = angle, nh = hauteur de l'oeil, nt = hauteur visee */
 if(a.nd){const q=ev(`(()=>{const a=window.__a;let l=nodes.filter(n=>n.t===a.nd&&!inCave(n.x)&&n.y>2);const dg=n=>{let d=0;near(n.x,n.z,o=>{if(o!==n&&hypot(o.x-n.x,o.z-n.z)<7)d++});return d+abs(getH(n.x+4,n.z)-getH(n.x-4,n.z))+abs(getH(n.x,n.z+4)-getH(n.x,n.z-4))};l=l.slice(0,900).map(n=>[dg(n),n]).sort((a,b)=>a[0]-b[0]);const n=l[a.ni||0][1];return[n.x,n.y,n.z,n.s]})()`);const r=(a.nr||9),g=a.na??.6;a.x=q[0]+Math.sin(g)*3;a.z=q[2]+Math.cos(g)*3;a.nohero=1;a.cam=[q[0]+Math.sin(g)*r,q[1]+(a.nh??1.7),q[2]+Math.cos(g)*r,q[0],q[1]+(a.nt??3)*q[3],q[2],1]}
 ev(`(()=>{const a=window.__a;if(!playing){startGame(0);}
 $('hud').style.display='none';
 if(a.qm!==undefined&&a.qm!==qm){qm=a.qm;setQ()}
 if(a.seed!==0)__seed(a.seed||777);
 WX.on=0;if(a.x!==undefined&&!a.keep){if(a.w){WX.on=1;WX.b=[secB(a.x,a.z)];WX.left=999}
  if(a.keepcs!==1){for(const c of[...cs])gone(c)}
  P.x=a.x;P.z=a.z;P.y=getH(a.x,a.z)+.02;P.vy=0;P.gr=true;P.yaw=a.yaw??(a.cy??PI);cy=a.cy??PI;cp=a.cp??-.12;cz=a.cz??5.2;if(a.t!==undefined)tod=a.t;if(a.season!==undefined)MP.se=a.season;
  if(a.pop){boot=true;for(let i=0;i<60;i++){spT=0;populate(0)}boot=false}
  lod(P.x,P.z,qm===2);FX.reset();if(SKY.taille)SKY.taille(a.hq?4096:1536,a.hq?640:320);SKY.reset();SKY.chaud(1)}})()`);
 const n=a.n??14,dt=a.dt??1/60,out=[],cv=document.getElementById('c');window.__fr=0;
 if(a.w){ev('WX.w=1')}
 for(let i=0;i<n+(a.seq||0);i++){window.__i=i;ev(`(()=>{const a=window.__a;P.hp=P.hpM||P.hp;if(a.t!==undefined&&a.x!==undefined)tod=a.t;step(${dt});if(a.w)WX.w=max(WX.w,.98);if(a.nohero){hero.visible=false;vm.visible=false}
   if(a.cam){const c=a.cam,u=a.seq?window.__i/60:0;cam.position.set(c[0]+(a.vel?.[0]||0)*u,c[1]+(c[6]?0:getH(c[0],c[2]))+(a.vel?.[1]||0)*u,c[2]+(a.vel?.[2]||0)*u);cam.lookAt(c[3]+(a.vel?.[0]||0)*u,c[4]+(c[6]?0:getH(c[0],c[2]))+(a.vel?.[1]||0)*u,c[5]+(a.vel?.[2]||0)*u);cam.fov=a.fov||62;cam.updateProjectionMatrix()}
   if(a.turn)cy+=a.turn/60;if(a.pre)eval(a.pre);FX.render()})()`);
  if(a.seq&&i>=n)out.push(cv.toDataURL('image/jpeg',.95));if(i%4===3&&i<n+(a.seq||0)-1)await new Promise(r=>setTimeout(r))}
 return a.seq?out:cv.toDataURL(a.png?'image/png':'image/jpeg',.95)};
window.__ev("window.__vu=(x,z,a,r,h,t)=>({x:x+Math.sin(a)*3,z:z+Math.cos(a)*3,nohero:1,cam:[x+Math.sin(a)*r,getH(x,z)+h,z+Math.cos(a)*r,x,getH(x,z)+t,z,1]});1");

/* jouer : k(code) enfonce une touche, r(code) la lâche, av(secondes, images rendues) fait avancer le jeu */
window.__ev("window.__k=c=>dispatchEvent(new KeyboardEvent('keydown',{code:c,key:c,bubbles:true}));window.__r=c=>dispatchEvent(new KeyboardEvent('keyup',{code:c,key:c,bubbles:true}));window.__av=(s,im=8)=>{try{noLock=true}catch(e){}if(menu==='set')open('');const n=Math.round(s*30);for(let i=0;i<n;i++){step(1/30);if(i>=n-im)FX.render()}const g=ren.getContext(),b=new Uint8Array(4);g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b);return JSON.stringify({x:+P.x.toFixed(2),y:+P.y.toFixed(2),z:+P.z.toFixed(2),hp:P.hp,tod:+tod.toFixed(3)})};1");
/* passe l'accueil comme un joueur : Terminé, puis le premier Brumal */
window.__ev("window.__deb=()=>{try{noLock=true}catch(e){}if(!playing)startGame(0);const v=[];if(!P.team?.length)for(let i=0;i<60&&!menu;i++)step(.05);for(let i=0;i<8;i++){if(!menu)for(let j=0;j<12&&!menu;j++)step(.05);if(!menu)break;const b=[...document.querySelectorAll('#menu button,#menu [data-fs],#menu b,#menu span,#menu i')].filter(b=>b.offsetParent&&!b.disabled),q=['Terminé','Choisir','Commencer','Compris','Fermer','Plus tard'].map(t=>b.find(e=>e.textContent.trim()===t)).find(Boolean);if(!q)break;v.push(q.textContent.trim());q.click();step(1/30)}keys.clear();WX.on=0;return v.join('>')+'|'+menu+'|'};1");
