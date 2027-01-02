// 웹 버전에서 더한 화면: 첫 전투 전 조작법, 전투가 끝난 뒤의 결과와 기록, 폰을 세로로 들었을 때의 안내.
// 게임 규칙은 건드리지 않는다. 원작은 발각된 뒤 말없이 타이틀로 돌아갔다.
const store={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
const coarse=()=>!!(window.matchMedia&&matchMedia('(pointer: coarse)').matches);
const clockText=s=>{s=Math.floor(s);return(s>=60?Math.floor(s/60)+'분 ':'')+s%60+'초'};
const guide={box:null,
 open(title,lines,acts){this.close();const d=document.createElement('div');d.id='guide';d.setAttribute('role','dialog');d.setAttribute('aria-label',title);
  const mk=(t,x,p)=>{const e=document.createElement(t);e.textContent=x;p.appendChild(e);return e},c=document.createElement('div');d.appendChild(c);mk('h2',title,c);for(const l of lines)mk('p',l,c);const a=document.createElement('div');c.appendChild(a);
  for(const[t,f]of acts){const b=mk('button',t,a);b.onclick=()=>{this.close();f&&f()}}
  document.body.appendChild(d);this.box=d;Time.timeScale=0;live.clear();const b=d.querySelector&&d.querySelector('button');if(b&&b.focus)b.focus()},
 close(){if(!this.box)return;this.box.remove();this.box=null;Time.timeScale=1;live.clear()},
 howTo(){const t=coarse();this.open('전쟁을 오래 끌수록 좋아요',[
   '유닛은 지도 양쪽 끝에서 나와요. '+(t?'화면을 밀어서 움직이고, 두 손가락을 오므리면':'화면을 끌어서 움직이고, 마우스 휠을 아래로 굴리면')+' 전체 지도가 열려요.',
   '아무 유닛이나 누르면 그 유닛으로 변장해요. 땅을 누르면 이동하고, 상대편을 누르면 공격해요.',
   '위쪽 숫자가 5:5에 가깝게 밀리는 쪽을 도와주세요. 한쪽이 전멸하면 정체가 드러나요.',
   '다른 유닛으로 갈아타려면 재선택을 누르세요.'],[['시작',()=>store.set('spy2315_guide','1')]])},
 result(sec){const best=+store.get('spy2315_best')||0,rec=sec>best;if(rec)store.set('spy2315_best',sec.toFixed(1));
  this.open('정체가 드러났어요',['한쪽 세력이 전멸해서 전쟁이 끝났어요.','전쟁을 끈 시간: '+clockText(sec)+(rec&&best?' (신기록!)':''),rec?(best?'이전 기록: '+clockText(best):'다음에는 이 기록을 넘겨 보세요.'):'최고 기록: '+clockText(best)],
   [['다시 하기',()=>{nextScene='Scene01'}],['처음으로',()=>{nextScene='Title'}]])}};
{const ob=SPYGame.onBuild,tk=SPYGame.tick,bk=SPYGame.back;
 SPYGame.onBuild=function(n,r){guide.close();this.war=0;this.done=false;ob.call(this,n,r);if(n==='Scene01'&&!store.get('spy2315_guide'))guide.howTo()};
 SPYGame.tick=function(){if(this.scene!=='Scene01')return tk.call(this);const w=GameObject.Find('WaveText'),d=w&&w.map.TextChangeScript.m_bSpyDetected;if(!d){this.war+=Time.deltaTime;return}
  if(!this.done&&(this.det+=DT)>2.5){this.done=true;guide.result(this.war)}};
 SPYGame.back=function(){if(guide.box&&!this.done){guide.close();store.set('spy2315_guide','1');return false}return bk.call(this)}}
addEventListener('keydown',e=>{if(e.code==='Escape'&&game&&game.scene==='Scene01'){e.preventDefault();game.back()}else if(e.code==='KeyH'&&game&&game.scene==='Scene01'&&!guide.box)guide.howTo()});
