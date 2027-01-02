# title -> stage select -> battle: disguise, move, minimap, scroll
def tap(x,y,t=.1): ev("touchEv(0,9,%d,%d)"%(x,y)); run(t); ev("touchEv(3,9,%d,%d)"%(x,y)); run(.3); print(x,y,ev("game.scene"))
ev("localStorage.setItem('spy2315_guide','1')"); run(1.5); shot('a1'); run(5); tap(580,240); run(1.5); print(ev("game.scene")); shot('a3'); tap(270,180); run(1.6); print(ev("game.scene"))
run(2)
U="GameObject.Find('MainCamera')"
W="(()=>{const o={};for(const a of agents)if(a.gameObject.map.Unit){const u=a.gameObject.map.Unit;o[a.name+':'+u.m_mode+':'+u.m_state+':'+u.m_health]=[Math.round(a.transform.position.x),Math.round(a.transform.position.z)]}return JSON.stringify(o)})()"
ev("(()=>{const a=[...agents].find(a=>a.name==='Titan').transform.position;a.y=40;%s.transform.position=a})()"%U); run(.1); shot('c1')
tap(390,180); run(.3); shot('c2'); print(ev("[...agents].filter(a=>a.gameObject.map.Unit&&a.gameObject.map.Unit.m_mode==='USER').map(a=>a.name)"))
tap(500,100); run(.4); shot('c3'); run(2); shot('c4')
# pinch
ev("touchEv(0,1,200,180);touchEv(0,2,560,180)"); run(.1); ev("touchEv(1,1,300,180);touchEv(1,2,460,180)"); run(.1); ev("touchEv(3,1,300,180);touchEv(3,2,460,180)"); run(2); shot('d1')
tap(390,180); run(2); shot('d2')
# swipe
p=ev("JSON.stringify(%s.transform.position)"%U); ev("touchEv(0,1,500,180)"); run(.05); ev("touchEv(1,1,300,180)"); run(.05); ev("touchEv(3,1,300,180)"); run(1.5); print(p,ev("JSON.stringify(%s.transform.position)"%U))
run(10); shot('d3'); run(20); print(ev(W)[:900]); 
import time
print(ev("(()=>{let a=performance.now();for(let i=0;i<300;i++)tick();return (performance.now()-a)/300})()"))
for i in range(30):
    run(12); 
    r=ev("[game.scene,Time.time,(GameObject.Find('StageManager')||{map:{}}).map.StageManager?.m_listPsionicUnitContainer.length,(GameObject.Find('StageManager')||{map:{}}).map.StageManager?.m_listEvolutonUnitContainer.length,GameObject.Find('WaveText')?.map.tk2dTextMesh.text]"); print(r)
    if i==6: shot('e1')
    if r[4]=='SPY DETECTED!': shot('e2'); run(6); print(ev("game.scene")); break
