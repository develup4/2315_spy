# Packs the exported scenes, art, sounds and scripts into build/www (a self-contained web page)
import json,os,re,shutil
from PIL import Image
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; T=os.path.dirname(P[:-1])+'/'
R=T+'unity/'; B=P+'build/'; out=B+'www'; shutil.rmtree(out,ignore_errors=True); os.makedirs(out+'/a')
# lossless WebP: the same pixels as PNG, about a third smaller to download
def save(im,path): im.save(path,'WEBP',lossless=True,quality=80,method=5)
b=json.load(open(B+'scenes.json'))
used={}; KP=dict(b['paths'])
for i,x in b['res'].items():
    p=x.get('tex') or x.get('audio')
    if not p: continue
    if p not in used:
        n=len(used)
        if 'tex' in x:
            im=Image.open(R+p); 
            gray='grayScaleToAlpha: 1' in open(R+p+'.meta',errors='replace').read()
            if gray: a=im.convert('L'); im=im.convert('RGB').convert('RGBA'); im.putalpha(a)
            im=im.convert('RGBA'); dst='a/%d.webp'%n; save(im,out+'/'+dst); used[p]=(dst,)+im.size
        else:
            dst='a/%d%s'%(n,os.path.splitext(p)[1].lower()); shutil.copy(R+p,out+'/'+dst); used[p]=(dst,)
    u=used[p]
    if 'tex' in x: x['tex'],x['w'],x['h']=u
    else: x['audio']=u[0]
    x.pop('max',None);x.pop('sprites',None)
# the committed scenes still use mid-presentation placeholders; wire in the finished art kept in Resources/Images/Output
O=T+'art/Images/Output/'; AN=O+'캐릭터/애니메이션/'
def addtex(key,im):
    n=len(used); dst='a/%d.webp'%n; used[key]=(dst,); save(im,out+'/'+dst); b['res'][key]={'tex':dst,'w':im.width,'h':im.height,'wrap':1}; return b['res'][key]
b['ov']={}
for name,f in {'maindisplay_background':'UI/타이틀/title.png','maindisplay_start':'UI/타이틀/play.png','maindisplay_exit':'UI/타이틀/exit.png','stagechoice_background':'UI/스테이지 선택/stage_out/stage_out.png','stagechoice_firststage':'UI/스테이지 선택/stage_out/1 stage_out.png','stagechoice_firststagechoice':'UI/스테이지 선택/stage_out/1 stage_out.png','stagechoice_secondstage':'UI/스테이지 선택/stage_out/2 stage_out.png'}.items():
    addtex('OV_'+name,Image.open(O+f).convert('RGBA')); b['ov'][name]='OV_'+name
sk=next(o['m_Script'] for f in b['files'].values() for o in f.values() if 'skeletonJSON' in o)
def unit(key,d,jf,ren,extra=None):
    import glob
    J=json.loads(open(d+jf,encoding='utf-8-sig').read()) if isinstance(jf,str) else jf
    A={}
    for k,v in J['animations'].items(): A[ren.get(k,k)]=v
    J['animations']=A
    names=set()
    for s in J['skins']['default'].values():
        for a,v in s.items(): names.add(v.get('name') or a)
    ims=sorted(((n,Image.open((extra or {}).get(n) or d+n+'.png').convert('RGBA')) for n in sorted(names)),key=lambda t:-t[1].height)
    W=512; x=y=h=0; pos={}
    for n,im in ims:
        if x+im.width+2>W: x=0;y+=h+2;h=0
        pos[n]=[x,y,im.width,im.height]; x+=im.width+2; h=max(h,im.height)
    H=y+h; sheet=Image.new('RGBA',(W,H))
    for n,im in ims: sheet.paste(im,tuple(pos[n][:2]))
    t=addtex('UT_'+key,sheet); t['pack']=pos; b['res']['UJ_'+key]={'text':json.dumps(J)}
    b['files']['U_'+key]={'1':{'T':'MonoBehaviour','m_Script':sk,'skeletonJSON':{'$':'UJ_'+key+':0'},'pack':'UT_'+key,'scale':1}}
    return J
unit('Berserker',AN+'Berserker/','NP_PS_Berserker.json',{'attack1':'attack'})
unit('Titan',AN+'Titan/Titan/','NP_PS_Titan.json',{'attack2':'attack'})
unit('Tempest',AN+'tempest/','NP_PS_Tempest.json',{'attack1':'attack'})
unit('Raptor',AN+'Raptor/','NP_EV_Raptor.json',{'attack1':'attack'})
V=unit('Viper',AN+'Viper/','NP_EV_Viper.json',{'attack2':'attack'})
unit('EvObserver',AN+'Evolution/Evolution/','NPC_EV_Observer.json',{})
# Leviathan only has a still image, so give it a simple breathing / lunge motion
def tl(sc=None,tr=None):
    bo={}
    if sc: bo['scale']=[{'time':t,'x':x,'y':y} for t,x,y in sc]
    if tr: bo['translate']=[{'time':t,'x':0,'y':y} for t,y in tr]
    return {'bones':{'body':bo},'slots':{'map':{'attachment':[{'time':0,'name':None}]},'body':{'attachment':[{'time':0,'name':'Leviathan'}]}}}
L={'bones':[{'name':'root'},{'name':'body','parent':'root'},{'name':'map','parent':'root'}],'slots':[{'name':'body','bone':'body','attachment':'Leviathan'},{'name':'map','bone':'map'}],'skins':{'default':{'body':{'Leviathan':{'width':223,'height':310}},'map':{'Evolution':{'width':95,'height':70}}}},
   'animations':{'idle':tl([(0,1,1),(1,1.03,.985),(2,1,1)]),'walk':tl([(0,1,1),(.6,.97,1.03),(1.2,1,1)]),'attack':tl(None,[(0,0),(.25,-14),(.4,18),(.8,0),(1.5,0)]),
    'map':{'bones':{'map':{'scale':[{'time':0,'x':1,'y':1},{'time':.4,'x':1.15,'y':1.15},{'time':.83,'x':1,'y':1}]}},'slots':{'body':{'attachment':[{'time':0,'name':None}]},'map':{'attachment':[{'time':0,'name':'Evolution'}]}}}}}
CO=O+'캐릭터/캐릭터 원본/'
unit('Leviathan',CO,L,{})
for i,p in KP.items():
    m=re.search(r'Prefeb/Unit/\w+/(\w+)\.prefab',p)
    if m and m[1]!='PsionicObserver':
        f=b['files'][i]; root=next(o for o in f.values() if o['T']=='Transform' and not o['m_Father'])
        for c in root['m_Children']:
            t=f[c['$']]; go=f[t['m_GameObject']['$']]
            if go['m_Name'] in('BerserkerAnimation','MinimapAnimation'):
                s=root['m_LocalScale']; t['m_LocalScale']={'x':1/s['x'],'y':1/s['z'],'z':1}
                for c in go['m_Component']:
                    o=f[c['$']]
                    if 'skeletonDataAsset' in o: o['skeletonDataAsset']={'$':'U_'+m[1]+':1'}
        print(m[1],root['m_LocalScale'])
KEEP={}
b['paths']=KEEP
json.dump(b,open(out+'/data.json','w'),ensure_ascii=False,separators=(',',':'))
js='\n'.join(open(P+f).read() for f in('runtime/unity.js','runtime/comps.js','game/spy.js','build/scripts.js','game/patch.js','game/guide.js','runtime/boot.js'))+'\nboot('+'SPYGame'+').catch(e=>{console.error(e.stack);for(const i of["l","m"]){const l=document.getElementById(i);if(l)l.remove()}const p=document.createElement("p");p.style.cssText="position:fixed;top:40%;left:8%;right:8%;text-align:center;color:#fff;font:16px/1.6 sans-serif";p.textContent=e.code==="NO_WEBGL2"?"이 브라우저에서는 게임 화면을 그릴 수 없어요 (WebGL2 필요). 최신 크롬, 엣지, 사파리, 파이어폭스에서 열어 주세요. 그래도 안 되면 브라우저 설정에서 하드웨어 가속을 켜 주세요.":"게임을 불러오지 못했어요. 새로고침해 보세요. ("+e.message+")";document.body.appendChild(p)});'
open(out+'/game.js','w').write(js); shutil.copy(P+'node_modules/planck/dist/planck.min.js',out)
open(out+'/index.html','w').write('''<!doctype html><html lang="ko"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover"><title>%s</title><style>html,body{margin:0;height:100%%;background:#000;overflow:hidden;touch-action:none;user-select:none;-webkit-user-select:none}canvas{position:fixed;inset:0;width:100vw;height:100vh;display:block}#l{position:fixed;left:25%%;right:25%%;top:50%%;height:6px;background:#333;border-radius:3px}#b{height:100%%;width:0;background:#4cc3f5;border-radius:3px}
#m{position:fixed;left:0;right:0;top:calc(50%% + 18px);text-align:center;color:#b9d6e6;font:15px/1.5 system-ui,"Apple SD Gothic Neo","Noto Sans KR",sans-serif}
#guide{position:fixed;inset:0;z-index:2;display:flex;background:rgba(3,10,16,.72);overflow:auto;touch-action:auto;font:16px/1.5 system-ui,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;color:#e9f6ff;word-break:keep-all}
#guide>div{margin:auto;max-width:560px;padding:18px 22px;box-sizing:border-box}#guide h2{margin:0 0 8px;font-size:22px;color:#7fdcff}#guide p{margin:0 0 7px}
#guide button{font:inherit;font-weight:700;color:#04222f;background:#5fd0f2;border:0;border-radius:8px;min-height:46px;padding:8px 26px;margin:8px 10px 0 0;cursor:pointer}#guide button+button{background:#31505f;color:#e9f6ff}@media (max-height:420px){#guide{font-size:14px}#guide>div{max-width:640px;padding:10px 18px}#guide h2{font-size:19px;margin-bottom:5px}#guide p{margin-bottom:4px}#guide button{margin-top:5px}}#guide button:focus-visible{outline:3px solid #fff}</style><canvas id="c"></canvas><div id="l"><div id="b"></div></div><div id="m">불러오는 중</div><script src="planck.min.js"></script><script src="game.js"></script></html>'''%'2315 SPY')
print('built',out)
