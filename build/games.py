GAMES = []
def G(**k): GAMES.append(k)

STAT = lambda id, label, v='0': f'<div class="stat"><span>{label}</span><b id="{id}">{v}</b></div>'
START = '<button class="btn" id="start">시작하기</button>'

# 1 숫자합 퍼즐 ------------------------------------------------------------
G(slug='sum', glyph='Σ', color='#ffd23f', title='숫자합 퍼즐',
  short='숫자 타일을 골라 목표 합을 맞추는 60초 덧셈 게임',
  h1='60초 안에 목표 합을 맞춰라',
  intro='숫자 타일을 골라 더한 값이 목표 숫자와 같아지면 타일이 터지고 점수가 올라가요. 한 번에 많은 타일을 쓸수록 점수가 커집니다.',
  box='''<div class="timebar"><i id="bar"></i></div>
<div style="display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:14px;flex-wrap:wrap">
<div style="font:400 20px Jua,sans-serif">목표 <b id="target" style="display:inline-block;min-width:64px;text-align:center;font:400 40px Jua,sans-serif;background:var(--acc);color:#fff;border:3px solid var(--line);border-radius:14px;padding:0 10px">10</b></div>
<div id="sum" style="font-weight:700;color:var(--soft)">지금 합 0</div></div>
<div id="board" class="grid" style="grid-template-columns:repeat(5,minmax(0,1fr))"></div>''',
  side=STAT('score','점수')+STAT('time','남은 시간','60')+STAT('best','최고 기록')+STAT('combo','연속 성공')+START+'<button class="btn ghost" id="clear">선택 취소</button>',
  how=[('목표 확인','빨간 칸의 목표 숫자를 확인해요. 목표는 매번 7에서 20 사이로 바뀝니다.'),
       ('타일 고르기','숫자판에서 타일을 눌러 골라요. 위치와 상관없이 아무 타일이나 고를 수 있고, 다시 누르면 선택이 풀려요.'),
       ('합 맞추기','고른 숫자의 합이 목표와 같아지면 타일이 터지고 새 숫자가 채워져요. 목표를 넘기면 선택이 초기화되고 연속 성공이 끊겨요.'),
       ('점수 쌓기','쓴 타일 수 × 10점에 연속 성공 보너스가 붙어요. 성공할 때마다 2초가 추가됩니다.')],
  tips=[('작은 숫자를 아껴 두세요.','1, 2, 3 같은 작은 숫자는 마지막에 합을 정확히 맞출 때 쓰기 좋아요. 큰 숫자로 목표에 가깝게 다가간 뒤 작은 숫자로 마무리하면 실수가 줄어듭니다.'),
        ('타일을 많이 쓸수록 이득이에요.','점수는 사용한 타일 수에 비례해요. 목표가 12라면 9+3보다 4+3+2+2+1이 두 배 넘는 점수를 줍니다.'),
        ('시간 보너스를 활용하세요.','성공할 때마다 2초가 늘어나서, 빠르게 연속으로 맞추면 60초보다 훨씬 오래 플레이할 수 있어요.')],
  js='''
const N=25,LIMIT=60;let S,best=getBest('sum'),last=0,raf;
const rnd=()=>1+Math.floor(Math.random()*9),nt=()=>7+Math.floor(Math.random()*14);
const fresh=()=>({nums:Array.from({length:N},rnd),sel:[],target:nt(),score:0,time:LIMIT,combo:0,run:false});
const board=$('board');
function draw(){
 board.innerHTML=S.nums.map((n,i)=>`<button type="button" data-i="${i}" class="${S.sel.includes(i)?'on':''}">${n}</button>`).join('');
 const sum=S.sel.reduce((a,i)=>a+S.nums[i],0);
 $('sum').textContent='지금 합 '+sum;$('target').textContent=S.target;$('score').textContent=S.score;
 $('time').textContent=Math.ceil(S.time);$('combo').textContent=S.combo;$('best').textContent=best;
 $('bar').style.width=Math.min(100,S.time/LIMIT*100)+'%';
}
board.addEventListener('click',e=>{
 const b=e.target.closest('button');if(!b||!S.run)return;
 const i=+b.dataset.i,k=S.sel.indexOf(i);k>=0?S.sel.splice(k,1):S.sel.push(i);
 const sum=S.sel.reduce((a,j)=>a+S.nums[j],0);
 if(sum===S.target){const u=S.sel.length;S.combo++;const g=u*10+(S.combo-1)*5;S.score+=g;S.time=Math.min(S.time+2,99);
  S.sel.forEach(j=>S.nums[j]=rnd());S.sel=[];S.target=nt();msg(`성공! 타일 ${u}개로 +${g}점`);}
 else if(sum>S.target){S.sel=[];S.combo=0;msg('목표를 넘었어요. 선택을 초기화했어요.');} else msg('');
 draw();
});
function tick(t){if(!S.run)return;if(last)S.time-=(t-last)/1000;last=t;
 if(S.time<=0){S.time=0;S.run=false;S.sel=[];if(S.score>best){best=S.score;setBest('sum',best);msg(`시간 끝! ${S.score}점, 새 최고 기록이에요!`)}else msg(`시간 끝! ${S.score}점을 얻었어요.`);draw();return}
 $('time').textContent=Math.ceil(S.time);$('bar').style.width=Math.min(100,S.time/LIMIT*100)+'%';raf=requestAnimationFrame(tick)}
$('start').addEventListener('click',()=>{cancelAnimationFrame(raf);S=fresh();S.run=true;last=0;msg('목표 합을 만들어 보세요!');draw();raf=requestAnimationFrame(tick)});
$('clear').addEventListener('click',()=>{if(!S.run)return;S.sel=[];msg('선택을 취소했어요.');draw()});
S=fresh();draw();msg('시작 버튼을 누르세요.');
''')

# 2 반응속도 --------------------------------------------------------------
G(slug='reaction', glyph='ms', color='#7fd6ff', title='반응속도 테스트',
  short='화면이 초록색으로 바뀌는 순간 눌러 반응 속도를 재요',
  h1='초록색이 되는 순간 누르세요',
  intro='빨간 화면이 초록색으로 바뀌는 순간 최대한 빨리 눌러 보세요. 다섯 번 잰 평균으로 내 반응 속도를 알려 드려요.',
  box='<button id="pad" type="button" style="width:100%;min-height:320px;border:3px solid var(--line);border-radius:18px;font:400 clamp(26px,6vw,40px)/1.3 Jua,sans-serif;color:#fff;background:#3b3b7a;cursor:pointer;padding:20px">눌러서 시작</button>',
  side=STAT('round','회차','0/5')+STAT('last','이번 기록','-')+STAT('avg','평균','-')+STAT('best','최고 평균','-')+START,
  how=[('시작하기','시작 버튼이나 화면을 눌러 테스트를 시작해요.'),('기다리기','화면이 빨간색인 동안은 기다려요. 1.5초에서 4초 사이 아무 때나 초록색으로 바뀝니다.'),
       ('누르기','초록색이 되면 바로 화면을 눌러요. 빨간색일 때 누르면 그 회차는 다시 해요.'),('결과 확인','다섯 번의 평균 반응 시간이 나와요. 숫자가 작을수록 빠른 거예요.')],
  tips=[('화면 중앙을 보세요.','색이 바뀌는 순간을 놓치지 않으려면 눈을 화면 가운데에 고정하고, 손가락은 화면 가까이에 두세요.'),
        ('리듬을 예측하지 마세요.','바뀌는 시간이 매번 달라서 박자를 맞추려 하면 오히려 너무 일찍 누르게 돼요. 색이 바뀌는 것을 보고 반응하는 연습이 중요해요.'),
        ('평균은 보통 200~300ms예요.','일반적인 사람의 시각 반응 시간은 0.2초에서 0.3초 사이로 알려져 있어요. 컨디션과 기기 화면에 따라 기록이 달라질 수 있어요.')],
  js='''
const pad=$('pad');let st='idle',t0=0,tm,rec=[],best=getBest('reaction');
const show=()=>{$('round').textContent=rec.length+'/5';$('best').textContent=best?best+'ms':'-'};
function wait(){st='wait';pad.style.background='#e2384f';pad.textContent='기다리세요…';
 tm=setTimeout(()=>{st='go';pad.style.background='#2fbf71';pad.textContent='지금 누르세요!';t0=performance.now()},1500+Math.random()*2500)}
function begin(){clearTimeout(tm);rec=[];$('last').textContent='-';$('avg').textContent='-';show();msg('');wait()}
pad.addEventListener('pointerdown',()=>{
 if(st==='idle'||st==='done')return begin();
 if(st==='wait'){clearTimeout(tm);msg('너무 빨라요! 이번 회차를 다시 할게요.');return wait()}
 if(st==='go'){const ms=Math.round(performance.now()-t0);rec.push(ms);$('last').textContent=ms+'ms';show();
  if(rec.length<5){msg('');pad.style.background='#3b3b7a';pad.textContent=ms+'ms · 눌러서 다음';st='between'}
  else{const a=Math.round(rec.reduce((x,y)=>x+y)/5);$('avg').textContent=a+'ms';st='done';pad.style.background='#3b3b7a';pad.textContent='평균 '+a+'ms · 다시 하려면 누르세요';
   if(!best||a<best){best=a;setBest('reaction',a);msg('새 최고 기록이에요!')}else msg('수고했어요!');show()}return}
 if(st==='between')wait();
});
$('start').addEventListener('click',begin);show();
''')

# 3 짝 맞추기 --------------------------------------------------------------
G(slug='memory', glyph='♥', color='#ff9fb2', title='카드 짝 맞추기',
  short='뒤집힌 카드 16장에서 같은 모양 8쌍을 찾아요',
  h1='같은 그림 카드를 찾아라',
  intro='뒤집힌 카드 16장 속에 같은 모양이 두 장씩 숨어 있어요. 두 장씩 뒤집어 최대한 적은 횟수로 8쌍을 모두 찾아 보세요.',
  box='<div id="board" class="grid" style="grid-template-columns:repeat(4,minmax(0,1fr))"></div>',
  side=STAT('moves','시도 횟수')+STAT('found','찾은 짝','0/8')+STAT('best','최소 시도','-')+START,
  how=[('카드 뒤집기','카드를 한 장 누르면 앞면이 보여요.'),('두 장 비교','두 번째 카드를 뒤집어 같은 모양이면 그대로 열려 있어요.'),
       ('다시 덮기','모양이 다르면 잠시 뒤 두 장 모두 다시 뒤집혀요. 위치를 잘 기억해 두세요.'),('완성','8쌍을 모두 찾으면 끝나요. 시도 횟수가 적을수록 좋은 기록이에요.')],
  tips=[('줄 단위로 외우세요.','한 번에 전부 외우기보다 "윗줄 왼쪽에 하트" 처럼 위치를 말로 붙여 기억하면 오래 남아요.'),
        ('모르는 카드부터 여세요.','첫 장은 아직 안 본 카드를 뒤집고, 그 모양을 이미 본 적이 있다면 두 번째로 그 자리를 여는 게 기본 전략이에요.'),
        ('최소 기록은 8번이에요.','운이 아주 좋으면 8번 만에 끝나지만, 보통 12~16번이면 잘한 기록이에요.')],
  js='''
const SY=['★','●','▲','■','◆','♥','♣','♠'];let cards,open,done,moves,lock,best=getBest('memory');const board=$('board');
function draw(){board.innerHTML=cards.map((c,i)=>{const up=open.includes(i)||done.includes(i);return `<button type="button" data-i="${i}" class="${done.includes(i)?'ok':up?'on':''}" aria-label="${up?c:'뒤집힌 카드'}">${up?c:'?'}</button>`}).join('');
 $('moves').textContent=moves;$('found').textContent=done.length/2+'/8';$('best').textContent=best||'-'}
function begin(){cards=[...SY,...SY].sort(()=>Math.random()-.5);open=[];done=[];moves=0;lock=false;msg('카드를 두 장씩 뒤집어 보세요.');draw()}
board.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||lock)return;const i=+b.dataset.i;if(open.includes(i)||done.includes(i))return;
 open.push(i);draw();if(open.length<2)return;moves++;const[a,c]=open;
 if(cards[a]===cards[c]){done.push(a,c);open=[];draw();if(done.length===16){if(!best||moves<best){best=moves;setBest('memory',moves);msg(`완성! ${moves}번 만에, 새 최고 기록이에요!`)}else msg(`완성! ${moves}번 만에 찾았어요.`);draw()}}
 else{lock=true;draw();setTimeout(()=>{open=[];lock=false;draw()},700)}});
$('start').addEventListener('click',begin);begin();
''')

# 4 순서 터치 -------------------------------------------------------------
G(slug='order', glyph='1→', color='#b8f28c', title='1부터 25까지',
  short='뒤섞인 숫자 1~25를 순서대로 빠르게 눌러요',
  h1='1부터 25까지 순서대로',
  intro='5×5 판에 숫자 1부터 25까지 뒤섞여 있어요. 1부터 차례대로 최대한 빨리 눌러 집중력과 시야를 넓혀 보세요.',
  box='<div id="board" class="grid" style="grid-template-columns:repeat(5,minmax(0,1fr))"></div>',
  side=STAT('next','다음 숫자','1')+STAT('time','기록','0.00')+STAT('best','최고 기록','-')+START,
  how=[('시작하기','시작 버튼을 누르면 숫자가 섞이고 시간이 흘러요.'),('순서대로 누르기','1, 2, 3… 순서대로 숫자를 눌러요. 누른 숫자는 초록색으로 바뀌어요.'),
       ('틀리면','순서가 틀린 숫자를 누르면 빨갛게 깜빡이고 0.5초가 더해져요.'),('완주','25까지 누르면 기록이 나와요. 짧을수록 좋아요.')],
  tips=[('눈은 한 발 앞서 움직이세요.','지금 누를 숫자를 누르는 동안 다음 숫자를 미리 찾아 두면 기록이 크게 줄어요.'),
        ('판 전체를 넓게 보세요.','숫자 하나하나를 훑기보다 판 가운데를 보면서 주변을 넓게 보는 연습을 하면 시야가 넓어져요.'),
        ('20초 안쪽이면 상위권이에요.','처음에는 30~40초가 흔해요. 몇 번 하다 보면 20초대로 빨라집니다.')],
  js='''
let nums,next,t0,raf,run=false,pen=0,best=getBest('order');const board=$('board');
const fmt=ms=>(ms/1000).toFixed(2);
function draw(){board.innerHTML=nums.map(n=>`<button type="button" data-n="${n}" class="${n<next?'ok':''}">${n}</button>`).join('');$('next').textContent=next>25?'끝':next;$('best').textContent=best?fmt(best):'-'}
function tick(){if(!run)return;$('time').textContent=fmt(performance.now()-t0+pen);raf=requestAnimationFrame(tick)}
function begin(){nums=Array.from({length:25},(_,i)=>i+1).sort(()=>Math.random()-.5);next=1;pen=0;run=true;t0=performance.now();msg('1부터 눌러요!');draw();cancelAnimationFrame(raf);tick()}
board.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||!run)return;const n=+b.dataset.n;
 if(n===next){next++;draw();if(next>25){run=false;const ms=performance.now()-t0+pen;$('time').textContent=fmt(ms);if(!best||ms<best){best=Math.round(ms);setBest('order',best);msg(`완주! ${fmt(ms)}초, 새 최고 기록이에요!`)}else msg(`완주! ${fmt(ms)}초 걸렸어요.`);draw()}}
 else if(n>next){pen+=500;b.classList.add('bad');setTimeout(()=>b.classList.remove('bad'),250);msg('순서가 틀렸어요. +0.5초')}});
$('start').addEventListener('click',begin);nums=Array.from({length:25},(_,i)=>i+1);next=1;draw();msg('시작 버튼을 누르세요.');
''')

# 5 색깔 글자 -------------------------------------------------------------
G(slug='color', glyph='색', color='#c9a6ff', title='색깔 글자 맞추기',
  short='글자의 뜻이 아니라 글자의 색을 골라요',
  h1='글자 말고 색을 보세요',
  intro='"파랑"이라는 글자가 빨간색으로 쓰여 있다면 정답은 빨강이에요. 30초 동안 헷갈리는 글자의 진짜 색을 최대한 많이 맞혀 보세요.',
  box='<div class="timebar"><i id="bar"></i></div><p class="big" id="word">준비</p><div class="choices" id="ch"></div>',
  side=STAT('score','맞힌 개수')+STAT('time','남은 시간','30')+STAT('best','최고 기록')+START,
  how=[('글자 보기','가운데에 색 이름이 나와요. 글자 뜻과 글자 색이 서로 다를 수 있어요.'),('색 고르기','아래 버튼 중 글자가 칠해진 색을 골라요. 글자 뜻은 무시하세요.'),
       ('점수','맞히면 1점, 틀리면 2초가 줄어요.'),('종료','30초가 지나면 끝나요. 많이 맞힐수록 좋은 기록이에요.')],
  tips=[('글자를 흐리게 보세요.','글자를 읽으려고 하면 뜻이 먼저 들어와요. 눈의 초점을 살짝 풀고 색 덩어리로 보면 덜 헷갈려요.'),
        ('버튼 위치를 외우세요.','버튼 순서는 매번 섞이지만, 버튼 색이 글자로만 적혀 있으니 위치보다 단어를 빠르게 읽는 연습도 도움이 돼요.'),
        ('이 현상의 이름은 스트룹 효과예요.','글자 뜻과 색이 다를 때 반응이 느려지는 현상을 심리학에서 스트룹 효과라고 불러요. 주의력 훈련에 자주 쓰여요.')],
  js='''
const C=[['빨강','#e2384f'],['파랑','#2f6fe4'],['초록','#1f9d55'],['노랑','#e0a800'],['보라','#8a4fd8'],['검정','#222']];
let ans,score,time,run=false,last=0,raf,best=getBest('color');
function q(){const w=C[Math.floor(Math.random()*C.length)];let c;do{c=C[Math.floor(Math.random()*C.length)]}while(c===w&&Math.random()<.8);ans=c[0];
 const el=$('word');el.textContent=w[0];el.style.color=c[1];
 const opts=[c,...C.filter(x=>x!==c).sort(()=>Math.random()-.5).slice(0,3)].sort(()=>Math.random()-.5);
 $('ch').innerHTML=opts.map(o=>`<button type="button" data-c="${o[0]}">${o[0]}</button>`).join('')}
$('ch').addEventListener('click',e=>{const b=e.target.closest('button');if(!b||!run)return;if(b.dataset.c===ans){score++;msg('정답!')}else{time-=2;msg('틀렸어요. -2초')}$('score').textContent=score;q()});
function tick(t){if(!run)return;if(last)time-=(t-last)/1000;last=t;if(time<=0){time=0;run=false;$('ch').innerHTML='';$('word').textContent='끝';$('word').style.color='';
 if(score>best){best=score;setBest('color',best);msg(`${score}개, 새 최고 기록이에요!`)}else msg(`${score}개 맞혔어요.`);$('best').textContent=best}
 $('time').textContent=Math.ceil(time);$('bar').style.width=time/30*100+'%';if(run)raf=requestAnimationFrame(tick)}
$('start').addEventListener('click',()=>{cancelAnimationFrame(raf);score=0;time=30;last=0;run=true;$('score').textContent=0;msg('');q();raf=requestAnimationFrame(tick)});
$('best').textContent=best;msg('시작 버튼을 누르세요.');
''')

# 6 암산 -----------------------------------------------------------------
G(slug='math', glyph='÷', color='#ffb36b', title='암산 스피드',
  short='60초 동안 사칙연산 문제를 최대한 많이 풀어요',
  h1='60초 암산 챌린지',
  intro='덧셈, 뺄셈, 곱셈, 나눗셈 문제가 연달아 나와요. 맞힐수록 문제가 어려워지니 60초 동안 몇 문제까지 풀 수 있는지 도전해 보세요.',
  box='<div class="timebar"><i id="bar"></i></div><p class="big" id="q">준비</p><div class="choices" id="ch"></div>',
  side=STAT('score','맞힌 문제')+STAT('time','남은 시간','60')+STAT('best','최고 기록')+START,
  how=[('문제 보기','가운데에 계산 문제가 나와요.'),('답 고르기','아래 네 개 중 정답을 눌러요.'),
       ('난이도 상승','맞힌 문제가 늘수록 숫자가 커지고 곱셈과 나눗셈이 나와요.'),('시간 관리','틀리면 3초가 줄어요. 60초가 끝나면 기록이 저장돼요.')],
  tips=[('10을 만드는 짝을 외우세요.','7+3, 6+4처럼 합이 10인 짝을 알면 받아올림이 있는 덧셈이 훨씬 빨라져요.'),
        ('보기로 거꾸로 확인하세요.','곱셈이 헷갈리면 보기의 끝자리 숫자만 비교해도 정답을 골라낼 수 있는 경우가 많아요.'),
        ('정확도가 먼저예요.','틀리면 3초가 깎여서, 급하게 찍는 것보다 한 번 더 확인하는 편이 결과적으로 점수가 높아요.')],
  js='''
let ans,score,time,run=false,last=0,raf,best=getBest('math');const r=(a,b)=>a+Math.floor(Math.random()*(b-a+1));
function q(){const lv=Math.min(4,1+Math.floor(score/5));const op=['+','−','×','÷'][r(0,lv>=3?3:lv>=2?2:1)];let a,b;
 if(op==='+'){a=r(2,10*lv*2);b=r(2,10*lv*2);ans=a+b}else if(op==='−'){a=r(5,10*lv*2+5);b=r(1,a);ans=a-b}
 else if(op==='×'){a=r(2,lv+6);b=r(2,9);ans=a*b}else{b=r(2,9);ans=r(2,lv+6);a=ans*b}
 $('q').textContent=`${a} ${op} ${b}`;const s=new Set([ans]);while(s.size<4){const d=ans+r(-10,10);if(d>=0)s.add(d)}
 $('ch').innerHTML=[...s].sort(()=>Math.random()-.5).map(v=>`<button type="button" data-v="${v}">${v}</button>`).join('')}
$('ch').addEventListener('click',e=>{const b=e.target.closest('button');if(!b||!run)return;if(+b.dataset.v===ans){score++;msg('정답!')}else{time-=3;msg(`틀렸어요. 정답은 ${ans}, -3초`)}$('score').textContent=score;q()});
function tick(t){if(!run)return;if(last)time-=(t-last)/1000;last=t;if(time<=0){time=0;run=false;$('ch').innerHTML='';$('q').textContent='끝';
 if(score>best){best=score;setBest('math',best);msg(`${score}문제, 새 최고 기록이에요!`)}else msg(`${score}문제 맞혔어요.`);$('best').textContent=best}
 $('time').textContent=Math.ceil(time);$('bar').style.width=time/60*100+'%';if(run)raf=requestAnimationFrame(tick)}
$('start').addEventListener('click',()=>{cancelAnimationFrame(raf);score=0;time=60;last=0;run=true;$('score').textContent=0;msg('');q();raf=requestAnimationFrame(tick)});
$('best').textContent=best;msg('시작 버튼을 누르세요.');
''')

# 7 별 잡기 --------------------------------------------------------------
G(slug='star', glyph='★', color='#ffe066', title='별 잡기',
  short='잠깐 나타나는 별을 잡고 폭탄은 피해요',
  h1='번쩍이는 별을 잡아라',
  intro='3×3 칸 어딘가에 별이 잠깐 나타났다 사라져요. 30초 동안 별을 최대한 많이 잡고, 가끔 나오는 폭탄은 피하세요.',
  box='<div id="board" class="grid" style="grid-template-columns:repeat(3,minmax(0,1fr))"></div>',
  side=STAT('score','점수')+STAT('time','남은 시간','30')+STAT('best','최고 기록')+START,
  how=[('시작하기','시작 버튼을 누르면 별이 나타나기 시작해요.'),('별 잡기','★가 나타난 칸을 누르면 1점이에요.'),
       ('폭탄 피하기','✕ 폭탄을 누르면 3점이 깎여요. 빈칸을 눌러도 1점이 깎여요.'),('점점 빨라져요','시간이 갈수록 별이 더 짧게 나타나요.')],
  tips=[('가운데를 보세요.','시선을 가운데 칸에 두면 아홉 칸이 모두 한눈에 들어와 반응이 빨라져요.'),
        ('폭탄은 색으로 구분하세요.','별은 노란색, 폭탄은 빨간색이에요. 모양보다 색으로 먼저 판단하면 실수가 줄어요.'),
        ('헛손질을 줄이세요.','빈칸을 누르면 점수가 깎이니, 미리 누르기보다 나타난 걸 보고 누르는 게 좋아요.')],
  js='''
let cells,score,time,run=false,last=0,raf,next=0,best=getBest('star');const board=$('board');
function draw(){board.innerHTML=cells.map((c,i)=>`<button type="button" data-i="${i}" class="${c==='★'?'on':c==='✕'?'bad':''}">${c}</button>`).join('')}
function spawn(){cells=Array(9).fill('');const i=Math.floor(Math.random()*9);cells[i]=Math.random()<.18?'✕':'★';draw();next=Math.max(450,1000-(30-time)*20)}
board.addEventListener('pointerdown',e=>{const b=e.target.closest('button');if(!b||!run)return;const c=cells[+b.dataset.i];
 if(c==='★'){score++;msg('잡았다!')}else if(c==='✕'){score-=3;msg('폭탄! -3점')}else{score--;msg('빈칸이에요. -1점')}$('score').textContent=score;spawn()});
function tick(t){if(!run)return;const dt=last?t-last:0;last=t;time-=dt/1000;next-=dt;if(next<=0)spawn();
 if(time<=0){time=0;run=false;cells=Array(9).fill('');draw();if(score>best){best=score;setBest('star',best);msg(`${score}점, 새 최고 기록이에요!`)}else msg(`${score}점을 얻었어요.`);$('best').textContent=best}
 $('time').textContent=Math.ceil(time);if(run)raf=requestAnimationFrame(tick)}
$('start').addEventListener('click',()=>{cancelAnimationFrame(raf);score=0;time=30;last=0;run=true;$('score').textContent=0;msg('');spawn();raf=requestAnimationFrame(tick)});
cells=Array(9).fill('');draw();$('best').textContent=best;msg('시작 버튼을 누르세요.');
''')

# 8 순서 기억 -------------------------------------------------------------
G(slug='pattern', glyph='◐', color='#8ee3c8', title='불빛 순서 기억',
  short='켜지는 칸의 순서를 기억해 그대로 따라 눌러요',
  h1='불빛 순서를 기억하세요',
  intro='아홉 칸 중 몇 칸이 차례로 켜져요. 켜진 순서대로 똑같이 눌러 보세요. 맞힐 때마다 순서가 한 칸씩 길어집니다.',
  box='<div id="board" class="grid" style="grid-template-columns:repeat(3,minmax(0,1fr))"></div>',
  side=STAT('level','단계','0')+STAT('best','최고 단계')+START,
  how=[('보기','시작하면 칸이 하나씩 노랗게 켜져요. 순서를 잘 봐 두세요.'),('따라 누르기','불이 다 꺼지면 같은 순서로 칸을 눌러요.'),
       ('단계 올리기','다 맞히면 다음 단계에서 순서가 하나 더 늘어나요.'),('종료','한 번이라도 틀리면 끝나요. 도달한 단계가 기록이에요.')],
  tips=[('숫자로 바꿔 외우세요.','칸에 1부터 9까지 번호를 붙여 "3, 7, 5"처럼 숫자로 외우면 길어져도 잘 기억나요.'),
        ('모양으로 묶으세요.','순서가 대각선이나 ㄱ자처럼 모양을 그리면 하나의 덩어리로 기억할 수 있어요.'),
        ('보통 7단계 안팎이에요.','사람이 짧게 기억할 수 있는 항목은 대략 7개 안팎이라고 알려져 있어요. 10단계를 넘기면 아주 잘한 거예요.')],
  js='''
let seq=[],pos=0,input=false,best=getBest('pattern');const board=$('board');
function draw(lit=-1,bad=-1){board.innerHTML=Array.from({length:9},(_,i)=>`<button type="button" data-i="${i}" class="${i===lit?'on':i===bad?'bad':''}" aria-label="${i+1}번 칸"></button>`).join('')}
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
async function play(){input=false;msg('잘 보세요…');await sleep(500);const sp=Math.max(280,550-seq.length*20);for(const i of seq){draw(i);await sleep(sp);draw();await sleep(150)}pos=0;input=true;msg('이제 따라 누르세요.')}
function nextLv(){seq.push(Math.floor(Math.random()*9));$('level').textContent=seq.length;play()}
board.addEventListener('click',async e=>{const b=e.target.closest('button');if(!b||!input)return;const i=+b.dataset.i;
 if(i===seq[pos]){draw(i);await sleep(150);draw();pos++;if(pos===seq.length){input=false;msg('정답!');await sleep(400);nextLv()}}
 else{input=false;draw(-1,i);const lv=seq.length-1;if(lv>best){best=lv;setBest('pattern',best);msg(`틀렸어요. ${lv}단계, 새 최고 기록이에요!`)}else msg(`틀렸어요. ${lv}단계까지 성공했어요.`);$('best').textContent=best}});
$('start').addEventListener('click',()=>{seq=[];nextLv()});draw();$('best').textContent=best;msg('시작 버튼을 누르세요.');
''')

# 9 초성 퀴즈 -------------------------------------------------------------
G(slug='chosung', glyph='ㄱㄴ', color='#9fd0ff', title='초성 퀴즈',
  short='초성만 보고 알맞은 단어를 골라요',
  h1='초성만 보고 맞혀 보세요',
  intro='"ㅅㄱ"를 보고 사과를 떠올릴 수 있나요? 초성 힌트와 주제를 보고 알맞은 단어를 60초 동안 최대한 많이 골라 보세요.',
  box='<div class="timebar"><i id="bar"></i></div><p id="cat" style="text-align:center;font-weight:700;color:var(--soft);margin:0">주제</p><p class="big" id="q">준비</p><div class="choices" id="ch"></div>',
  side=STAT('score','맞힌 개수')+STAT('time','남은 시간','60')+STAT('best','최고 기록')+START,
  how=[('초성 보기','가운데에 단어의 초성과 주제가 나와요.'),('단어 고르기','아래 네 단어 중 초성이 맞는 단어를 골라요. 비슷한 초성의 함정 보기도 섞여 있어요.'),
       ('점수','맞히면 1점, 틀리면 3초가 줄어요.'),('종료','60초가 지나면 끝나요.')],
  tips=[('주제를 먼저 보세요.','주제를 알면 떠올릴 단어의 범위가 좁아져서 훨씬 빨리 답이 나와요.'),
        ('첫 글자만 비교하세요.','보기 중 첫 초성이 다른 단어를 먼저 지우면 남는 보기가 한두 개뿐인 경우가 많아요.'),
        ('어휘력 놀이로 좋아요.','아이와 함께 하면 단어와 맞춤법을 자연스럽게 익힐 수 있어요.')],
  js='''
const W={'과일':'사과 바나나 포도 딸기 수박 참외 복숭아 귤 레몬 자두 망고 키위 체리 앵두 오렌지','동물':'호랑이 사자 코끼리 기린 토끼 강아지 고양이 다람쥐 거북이 펭귄 하마 여우 늑대 판다 원숭이',
'음식':'김치 비빔밥 떡볶이 라면 불고기 김밥 순대 만두 냉면 짜장면 갈비 잡채 된장국 치킨 피자','물건':'연필 지우개 가방 시계 안경 우산 의자 책상 컵 숟가락 냉장고 거울 베개 이불 칫솔',
'장소':'학교 병원 공원 시장 도서관 바다 은행 극장 공항 우체국 놀이터 미용실 편의점 식당 박물관'};
const CH='ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ';const cho=w=>[...w].map(c=>{const k=c.charCodeAt(0)-44032;return k>=0&&k<11172?CH[Math.floor(k/588)]:c}).join('');
const ALL=Object.entries(W).flatMap(([c,s])=>s.split(' ').map(w=>[c,w]));
let ans,score,time,run=false,last=0,raf,best=getBest('chosung');
function q(){const[c,w]=ALL[Math.floor(Math.random()*ALL.length)];ans=w;$('cat').textContent='주제: '+c;$('q').textContent=cho(w);
 const pool=ALL.filter(x=>x[1]!==w&&cho(x[1])!==cho(w)).sort((a,b)=>(cho(b[1])[0]===cho(w)[0])-(cho(a[1])[0]===cho(w)[0])||Math.random()-.5);
 const opts=[w,...pool.slice(0,6).sort(()=>Math.random()-.5).slice(0,3).map(x=>x[1])].sort(()=>Math.random()-.5);
 $('ch').innerHTML=opts.map(o=>`<button type="button" data-w="${o}">${o}</button>`).join('')}
$('ch').addEventListener('click',e=>{const b=e.target.closest('button');if(!b||!run)return;if(b.dataset.w===ans){score++;msg('정답!')}else{time-=3;msg(`틀렸어요. 정답은 ${ans}, -3초`)}$('score').textContent=score;q()});
function tick(t){if(!run)return;if(last)time-=(t-last)/1000;last=t;if(time<=0){time=0;run=false;$('ch').innerHTML='';$('q').textContent='끝';
 if(score>best){best=score;setBest('chosung',best);msg(`${score}개, 새 최고 기록이에요!`)}else msg(`${score}개 맞혔어요.`);$('best').textContent=best}
 $('time').textContent=Math.ceil(time);$('bar').style.width=time/60*100+'%';if(run)raf=requestAnimationFrame(tick)}
$('start').addEventListener('click',()=>{cancelAnimationFrame(raf);score=0;time=60;last=0;run=true;$('score').textContent=0;msg('');q();raf=requestAnimationFrame(tick)});
$('best').textContent=best;msg('시작 버튼을 누르세요.');
''')

# 10 슬라이드 -------------------------------------------------------------
G(slug='slide', glyph='⇆', color='#ffc2e2', title='숫자 슬라이드',
  short='빈칸으로 타일을 밀어 1부터 8까지 정렬해요',
  h1='타일을 밀어 순서대로',
  intro='3×3 판에서 빈칸 옆의 타일을 눌러 밀어 보세요. 1부터 8까지 순서대로 맞추고 빈칸을 오른쪽 아래로 보내면 완성이에요.',
  box='<div id="board" class="grid" style="grid-template-columns:repeat(3,minmax(0,1fr))"></div>',
  side=STAT('moves','이동 횟수')+STAT('best','최소 이동','-')+START,
  how=[('섞기','시작 버튼을 누르면 타일이 섞여요. 항상 풀 수 있는 배치로만 섞여요.'),('밀기','빈칸과 붙어 있는 타일을 누르면 빈칸 쪽으로 움직여요.'),
       ('정렬','윗줄 1 2 3, 가운데 4 5 6, 아랫줄 7 8 순서로 맞춰요.'),('완성','다 맞추면 이동 횟수가 기록돼요. 적을수록 좋아요.')],
  tips=[('윗줄부터 끝내세요.','1, 2, 3을 먼저 맞춘 뒤 윗줄은 건드리지 않고 아래 두 줄만 움직이면 훨씬 쉬워요.'),
        ('3은 돌려서 넣으세요.','윗줄 마지막 칸은 바로 넣기 어려워요. 3을 6 자리에 먼저 두고 빈칸을 돌려 함께 올리는 방법을 써 보세요.'),
        ('마지막 두 줄은 회전이에요.','4 5 6 7 8은 빈칸을 원을 그리듯 돌리면서 하나씩 제자리로 보내면 돼요.')],
  js='''
let t,moves,run=false,best=getBest('slide');const board=$('board');
const goal=[1,2,3,4,5,6,7,8,0];
function draw(){board.innerHTML=t.map((n,i)=>n?`<button type="button" data-i="${i}" class="${run?'':n===goal[i]?'ok':''}">${n}</button>`:`<button type="button" data-i="${i}" disabled style="background:transparent;box-shadow:none;border-style:dashed" aria-label="빈칸"></button>`).join('');$('moves').textContent=moves;$('best').textContent=best||'-'}
const adj=(a,b)=>Math.abs(a%3-b%3)+Math.abs((a/3|0)-(b/3|0))===1;
function shuffle(){t=[...goal];let z=8,prev=-1;for(let k=0;k<200;k++){const nb=[0,1,2,3,4,5,6,7,8].filter(j=>adj(j,z)&&j!==prev);const j=nb[Math.floor(Math.random()*nb.length)];[t[z],t[j]]=[t[j],t[z]];prev=z;z=j}
 if(t.join()===goal.join())shuffle()}
board.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||!run)return;const i=+b.dataset.i,z=t.indexOf(0);if(!adj(i,z))return;
 [t[z],t[i]]=[t[i],t[z]];moves++;if(t.join()===goal.join()){run=false;if(!best||moves<best){best=moves;setBest('slide',moves);msg(`완성! ${moves}번, 새 최고 기록이에요!`)}else msg(`완성! ${moves}번 만에 맞췄어요.`)}draw()});
$('start').addEventListener('click',()=>{shuffle();moves=0;run=true;msg('빈칸 옆 타일을 눌러 밀어 보세요.');draw()});
t=[...goal];moves=0;draw();msg('시작 버튼을 누르세요.');
''')
