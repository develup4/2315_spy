// 제목에서 전투, 결과 화면까지 한 바퀴. 사용: node test/play.mjs
import { ev, run, text, press, saved, ok, done } from './headless.mjs';
run(6.5); ok('로고 뒤에 제목 화면', ev('game.scene') === 'Title');
ev("nextScene='Scene01'"); run(1); ok('첫 전투 전에 조작법이 나온다', text('guide').includes('변장'));
const t = ev('Time.time'); run(2); ok('조작법을 읽는 동안 전투가 멈춘다', ev('Time.time') === t);
press('#guide button', '시작'); run(1); ok('닫으면 전투가 시작된다', !text('guide') && ev('Time.timeScale') === 1);
for (let i = 0; i < 300 && !text('guide'); i++) run(5);
ok('한쪽이 전멸하면 결과가 나온다', text('guide').includes('전쟁을 끈 시간')); ok('기록을 저장한다', +saved.spy2315_best > 30);
press('#guide button', '다시 하기'); run(1); ok('다시 하기', ev('game.scene') === 'Scene01' && !text('guide'));
ev('game.back()'); run(.1); ok('뒤로 가면 제목으로', ev('game.scene') === 'Title'); done();
