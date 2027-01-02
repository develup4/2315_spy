'use strict';
async function boot(g){game=g;const cvs=document.getElementById('c'),bar=document.getElementById('b');initGL(cvs);
 const fit=()=>{const r=Math.min(window.devicePixelRatio||1,3);cvs.width=Math.round(innerWidth*r);cvs.height=Math.round(innerHeight*r);g.resize(cvs.width,cvs.height)};fit();addEventListener('resize',fit);
 B=await(await fetch('data.json')).json();A.img=new Map();const im=Object.values(B.res).filter(x=>x.tex),au=Object.values(B.res).filter(x=>x.audio);let n=0;const N=im.length+au.length,msg=document.getElementById('m'),up=()=>{const p=Math.round(++n/N*100);bar.style.width=p+'%';if(msg)msg.textContent='불러오는 중 '+p+'%'};
 const seen=new Set();await Promise.all(im.map(x=>{if(seen.has(x.tex)){up();return}seen.add(x.tex);return new Promise((ok,no)=>{const go=k=>{const i=new Image();i.onload=()=>{A.img.set(x.tex,i);up();ok()};i.onerror=()=>k<2?setTimeout(go,600*(k+1),k+1):no(Error('그림 '+x.tex));i.src=x.tex};go(0)})}));
 await Promise.all(au.map(async x=>{try{const b=await(await fetch(x.audio)).arrayBuffer();getClip(x).buf=await AC.decodeAudioData(b)}catch(e){console.error('audio',x.audio,e.message)}up()}));
 const ev=(t,e)=>{e.preventDefault();if(AC.state!=='running')AC.resume();for(const c of e.changedTouches)touchEv(t,c.identifier,c.clientX,c.clientY)};const o={passive:false};
 cvs.addEventListener('touchstart',e=>ev(0,e),o);cvs.addEventListener('touchmove',e=>ev(1,e),o);cvs.addEventListener('touchend',e=>ev(3,e),o);cvs.addEventListener('touchcancel',e=>ev(3,e),o);
 let md=false;cvs.addEventListener('mousedown',e=>{md=true;AC.resume();touchEv(0,'m',e.clientX,e.clientY)});addEventListener('mousemove',e=>{if(md)touchEv(1,'m',e.clientX,e.clientY)});addEventListener('mouseup',e=>{if(md){md=false;touchEv(3,'m',e.clientX,e.clientY)}});
 const vis=()=>{if(document.hidden&&g.onHide)g.onHide();paused=document.hidden;live.clear();if(paused)AC.suspend();else{AC.resume();last=performance.now()}};document.addEventListener('visibilitychange',vis);
  // PC: 마우스 휠을 아래로 굴리면 두 손가락 오므리기(핀치)로 바꿔 미니맵을 연다
 cvs.addEventListener('wheel',e=>{e.preventDefault();if(e.deltaY<=0||live.has('w0'))return;if(AC.state!=='running')AC.resume();const x=innerWidth/2,y=innerHeight/2,d=innerHeight*.3;
  touchEv(0,'w0',x-d,y);touchEv(0,'w1',x+d,y);setTimeout(()=>{touchEv(1,'w0',x-d*.3,y);touchEv(1,'w1',x+d*.3,y)},80);setTimeout(()=>{touchEv(3,'w0',x-d*.3,y);touchEv(3,'w1',x+d*.3,y)},220)},o);
 document.getElementById('l').remove();if(msg)msg.remove();physReset();loadScene(g.first);window.READY=true;last=performance.now();requestAnimationFrame(frame)}
