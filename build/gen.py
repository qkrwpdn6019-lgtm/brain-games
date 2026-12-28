import sys, html
import os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from games import GAMES as _G
from quizzes import QUIZZES
for _g in _G: _g.setdefault('cat', '두뇌 게임')
GAMES = QUIZZES + _G
OUT = os.path.dirname(HERE) + '/'
SITE = '1분 두뇌 게임'
EMAIL = 'qkrwpdn76@naver.com'
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jua&family=Noto+Sans+KR:wght@400;600;700&display=swap">\n<link rel="stylesheet" href="style.css">'

def head(title, desc, search=None):
    s = f'\n<meta name="claude:search" content="{html.escape(search)}">' if search else ''
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>{s}
<meta name="description" content="{html.escape(desc)}">
<!-- 애드센스 승인 후 여기에 애드센스 코드 한 줄을 붙여 넣으세요 -->
{FONTS}
<script>if(window.self!==window.top)document.documentElement.classList.add('embed')</script>
</head>
<body>
<header><div class="wrap">
  <a class="logo" href="index.html"><b>Σ</b>{SITE}</a>
  <nav><a href="index.html">전체 게임</a><a href="about.html">소개</a><a href="privacy.html">개인정보처리방침</a></nav>
</div></header>
'''

FOOT = f'''<footer><div class="wrap">
  <span>© 2026 {SITE} · 문의 {EMAIL}</span>
  <span><a href="about.html">소개</a> · <a href="privacy.html">개인정보처리방침</a></span>
</div></footer>
'''
HELP = "const $=i=>document.getElementById(i);const getBest=k=>{try{return +localStorage.getItem('mg-'+k)||0}catch(e){return 0}};const setBest=(k,v)=>{try{localStorage.setItem('mg-'+k,v)}catch(e){}};const msg=t=>{$('msg').textContent=t};"

def game_page(g):
    others = ''.join(f'<a href="{o["slug"]}.html">{o["title"]}</a>' for o in GAMES if o is not g and o['cat'] == g['cat'])
    how = ''.join(f'<li><strong>{i+1}. {a}</strong>{b}</li>' for i, (a, b) in enumerate(g['how']))
    tips = ''.join(f'<p><b>{a}</b> {b}</p>' for a, b in g['tips'])
    return head(f'{g["title"]} - {SITE}', g['short'] + '. 설치 없이 브라우저에서 바로 하는 무료 게임.',
                f'{g["title"]}: {g["short"]}. 무료 브라우저 미니 게임 페이지로, 게임판 옆에 점수와 최고 기록이 있고 아래에 게임 방법과 공략 팁이 있습니다.') + f'''<main>
<section class="hero"><div class="wrap">
  <h1>{g["h1"]}</h1>
  <p>{g["intro"]}</p>
  <div class="game">
    <div class="board-box">{g["box"]}<p id="msg" aria-live="polite"></p></div>
    <div class="side">{g["side"]}</div>
  </div>
</div></section>
<!-- 광고 자리 1: 애드센스 승인 후 광고 단위 코드를 이 div 안에 넣으세요 -->
<div class="ad wrap"></div>
<section><div class="wrap">
  <h2>게임 방법</h2>
  <ol class="steps">{how}</ol>
</div></section>
<section style="padding-top:0"><div class="wrap prose">
  <h2>공략 팁</h2>
  {tips}
  <h2>다른 게임도 해 보세요</h2>
  <div class="more">{others}</div>
</div></section>
<!-- 광고 자리 2 -->
<div class="ad wrap"></div>
</main>
{FOOT}<script>
{{
{HELP}
{g["js"]}
}}
</script>
</body>
</html>
'''

def index():
    cats = []
    for g in GAMES:
        if g['cat'] not in cats: cats.append(g['cat'])
    card = lambda g: f'<a class="gcard" href="{g["slug"]}.html"><i style="background:{g["color"]}">{g["glyph"]}</i><b>{g["title"]}</b><span>{g["short"]}</span></a>'
    cards = ''.join(f'<h2 style="margin:28px 0 14px">{c}</h2><div class="cards">' + ''.join(card(g) for g in GAMES if g['cat'] == c) + '</div>' for c in cats)
    return head(f'{SITE} - 무료 상식 퀴즈와 두뇌 게임', f'설치 없이 바로 하는 무료 상식 퀴즈와 두뇌 게임 {len(GAMES)}종. 한국사 퀴즈, 숫자 퍼즐, 반응속도, 기억력 게임까지.',
                '설치 없이 브라우저에서 바로 하는 상식 퀴즈와 1분짜리 두뇌 게임을 모은 사이트의 메인 페이지입니다. 노란 배너 아래 색색의 게임 카드가 격자로 놓여 있고, 숫자 퍼즐, 반응속도 테스트, 카드 짝 맞추기, 암산, 초성 퀴즈 같은 미니 게임 모음, 캐주얼 게임 포털입니다.') + f'''<main>
<section class="hero"><div class="wrap">
  <h1>상식 퀴즈와 1분 두뇌 게임</h1>
  <p>설치도 회원가입도 없이 바로 시작하세요. 매주 새 주제의 상식 퀴즈가 추가되고, 숫자·기억력·반응속도 게임도 즐길 수 있어요.</p>
  {cards}
</div></section>
<!-- 광고 자리 1 -->
<div class="ad wrap"></div>
<section><div class="wrap prose">
  <h2>이런 분께 추천해요</h2>
  <p>출퇴근길이나 점심시간처럼 짧게 쉬는 동안 머리를 쓰고 싶은 분, 아이와 함께 덧셈과 단어 놀이를 하고 싶은 부모님, 집중력과 기억력을 가볍게 훈련하고 싶은 분 모두 즐길 수 있어요. 모든 게임은 휴대폰과 컴퓨터에서 똑같이 동작합니다.</p>
  <h2>게임 고르는 법</h2>
  <p><b>계산을 좋아한다면</b> 숫자합 퍼즐과 암산 스피드를 해 보세요. <b>순발력을 시험하고 싶다면</b> 반응속도 테스트와 별 잡기가 좋아요. <b>기억력을 키우고 싶다면</b> 카드 짝 맞추기와 불빛 순서 기억을, <b>집중력과 시야</b>를 넓히고 싶다면 1부터 25까지와 색깔 글자 맞추기를 추천해요. 단어 놀이가 좋다면 초성 퀴즈, 차분하게 머리를 쓰고 싶다면 숫자 슬라이드가 잘 맞아요.</p>
  <h2>자주 묻는 질문</h2>
  <details><summary>정말 무료인가요?</summary><p>네. 모든 게임은 무료이고 회원가입도 필요 없어요. 사이트 운영비는 페이지에 표시되는 광고로 충당합니다.</p></details>
  <details><summary>최고 기록은 어디에 저장되나요?</summary><p>지금 쓰는 기기의 브라우저에만 저장되고 서버로 보내지 않아요. 브라우저 데이터를 지우면 기록도 사라져요.</p></details>
  <details><summary>새 게임이 추가되나요?</summary><p>새로운 게임과 난이도를 꾸준히 추가할 예정이에요. 원하는 게임이 있다면 {EMAIL}로 알려 주세요.</p></details>
</div></section>
<!-- 광고 자리 2 -->
<div class="ad wrap"></div>
</main>
{FOOT}</body>
</html>
'''

def simple(title, body):
    return head(f'{title} - {SITE}', f'{SITE} {title}') + f'<main><section><div class="wrap prose">\n{body}\n</div></section></main>\n{FOOT}</body>\n</html>\n'

ABOUT = f'''<h1>{SITE} 소개</h1>
<p>{SITE}은 설치 없이 브라우저에서 바로 즐기는 짧은 두뇌 게임 모음이에요. 출퇴근길이나 쉬는 시간에 1분만 투자해 계산력, 기억력, 순발력, 어휘력을 깨울 수 있도록 만들었습니다.</p>
<h2>제공하는 게임</h2>
<ul>{''.join(f'<li><a href="{g["slug"]}.html">{g["title"]}</a>: {g["short"]}</li>' for g in GAMES)}</ul>
<h2>운영 원칙</h2>
<p>회원가입이나 개인정보 입력 없이 누구나 무료로 이용할 수 있어요. 사이트 운영비는 페이지에 표시되는 광고로 충당합니다. 새로운 게임과 난이도를 계속 추가할 예정이에요.</p>
<h2>문의</h2>
<p>게임 오류 제보나 제안은 이메일로 보내 주세요.<br>이메일: {EMAIL}</p>'''

PRIVACY = f'''<h1>개인정보처리방침</h1>
<p>{SITE}(이하 "사이트")은 이용자의 개인정보를 소중히 여기며 관련 법령을 지킵니다. 시행일: 2026년 12월 21일</p>
<h2>1. 수집하는 정보</h2>
<p>사이트는 회원가입 기능이 없으며 이름, 연락처 같은 개인정보를 직접 수집하지 않습니다. 게임 최고 기록은 이용자 기기의 브라우저 저장소(localStorage)에만 저장되며 서버로 전송되지 않습니다.</p>
<h2>2. 쿠키와 광고</h2>
<p>사이트는 Google 애드센스 광고를 게재합니다. Google을 포함한 제3자 광고 사업자는 쿠키를 사용해 이용자의 이 사이트 및 다른 사이트 방문 기록을 바탕으로 광고를 게재할 수 있습니다.</p>
<p>Google은 광고 쿠키를 사용해 이용자가 이 사이트나 인터넷의 다른 사이트를 방문한 기록에 맞춰 광고를 게재합니다. 이용자는 <a href="https://adssettings.google.com">Google 광고 설정</a>에서 맞춤 광고를 해제할 수 있으며, <a href="https://www.aboutads.info">www.aboutads.info</a>에서 제3자 광고 사업자의 맞춤 광고 쿠키를 해제할 수 있습니다.</p>
<p>Google이 수집한 데이터를 사용하는 방법은 <a href="https://policies.google.com/technologies/partner-sites">Google 파트너 사이트 정책</a>에서 확인할 수 있습니다.</p>
<h2>3. 방문 통계</h2>
<p>사이트 개선을 위해 Google 서치 콘솔 등 도구로 익명화된 방문 통계를 확인할 수 있습니다. 이 정보로 개인을 식별하지 않습니다.</p>
<h2>4. 쿠키 거부 방법</h2>
<p>이용자는 브라우저 설정에서 쿠키 저장을 거부하거나 삭제할 수 있습니다. 쿠키를 거부해도 게임 이용에는 지장이 없습니다.</p>
<h2>5. 문의처</h2>
<p>개인정보 관련 문의는 아래로 연락해 주세요.<br>이메일: {EMAIL}</p>
<h2>6. 방침 변경</h2>
<p>이 방침이 바뀌면 이 페이지에 시행일과 함께 공지합니다.</p>'''

files = {'index.html': index(), 'about.html': simple('소개', ABOUT), 'privacy.html': simple('개인정보처리방침', PRIVACY)}
for g in GAMES: files[g['slug'] + '.html'] = game_page(g)
for n, c in files.items(): open(OUT + n, 'w').write(c)
# sitemap + robots (도메인 정해지면 DOMAIN만 바꾸면 됨)
DOMAIN = 'https://qkrwpdn6019-lgtm.github.io/brain-games'
open(OUT + 'sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{DOMAIN}/{n}</loc></url>\n' for n in files) + '</urlset>\n')
open(OUT + 'robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')
print(sorted(files))
