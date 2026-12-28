"""상식 퀴즈 블로그 원고 생성: python3 quizblog.py <topic-prefix> <start-number>"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from quizzes import QUIZZES
BASE = 'https://qkrwpdn6019-lgtm.github.io/brain-games/'
OUT = os.path.join(os.path.dirname(HERE), 'blog-posts') + '/'
prefix, start = sys.argv[1], int(sys.argv[2])
TITLES = {
 'korean-kings': '조선의 왕 퀴즈: 업적 보고 어느 왕인지 맞히기 (한국사 상식)',
 'korean-ox': '한국사 OX 퀴즈 24문제: 맞으면 O, 틀리면 X (해설 포함)',
 'korean-chosung': '역사 인물 초성 퀴즈: ㅇㅅㅅ은 누구? 한국사 인물 맞히기',
 'korean-years': '한국사 연도 퀴즈: 고려 건국부터 서울 올림픽까지 몇 년?',
 'korean-order': '한국사 순서 퀴즈: 두 사건 중 먼저 일어난 일은?',
 'korean-heritage': '문화유산 퀴즈: 첨성대·무령왕릉·팔만대장경은 어느 나라?',
 'korean-blank': '한국사 빈칸 채우기 퀴즈: 교과서 핵심 문장 23개',
 'korean-events': '한국사 사건 맞히기 퀴즈: 갑신정변·임오군란·아관파천 구분하기',
 'korean-timeattack': '삼국 시대 OX 타임어택: 60초 동안 몇 문제 맞힐까?',
 'korean-wrong': '한국사 틀린 것 고르기 퀴즈: 넷 중 하나만 틀렸다',
}
qz = [q for q in QUIZZES if q['slug'].startswith(prefix)]
for n, g in enumerate(qz, start):
    url = BASE + g['slug'] + '.html'
    ex = ''.join(f'<h3>예시 {k+1}. {q["q"]}</h3>\n<p>보기: {" / ".join(q["o"])}</p>\n<p><b>정답: {q["a"]}</b>. {q["e"]}</p>\n' for k, q in enumerate(g['qs'][:3]))
    how = ''.join(f'<li><b>{a}</b>: {b}</li>' for a, b in g['how'])
    tips = ''.join(f'<h3>{a.rstrip(".")}</h3>\n<p>{b}</p>\n' for a, b in g['tips'])
    faq = ''.join(f'<h3>Q. {a}</h3>\n<p>{b}</p>\n' for a, b in g['faq'])
    others = ''.join(f'<li>{o["title"]}: {o["short"]}</li>' for o in qz if o is not g)
    body = f'''<!-- 제목: {TITLES.get(g["slug"], g["title"])} -->
<!-- 블로거 HTML 보기에 붙여 넣기 -->
<p>{g["intro"]} 설치나 회원가입 없이 아래에서 바로 풀 수 있어요.</p>

<div style="max-width:760px;margin:20px auto">
<iframe src="{url}" title="{g["title"]}" width="100%" height="860" style="border:0;border-radius:16px;max-width:100%" loading="lazy"></iframe>
<p style="text-align:center;font-size:14px">퀴즈가 안 보이면 <a href="{url}" target="_blank" rel="noopener">여기를 눌러 새 창에서 열어 주세요</a>.</p>
</div>

<h2>{g["title"]}는 어떤 퀴즈인가요?</h2>
<p>{g["bg"]} 문제 은행에는 {len(g["qs"])}문제가 들어 있고, 정답을 고르면 바로 짧은 해설이 나와요.</p>

<h2>예시 문제 미리 보기</h2>
{ex}
<h2>푸는 방법</h2>
<ol>{how}</ol>

<h2>점수를 올리는 팁</h2>
{tips}
<h2>자주 묻는 질문</h2>
{faq}
<h2>같은 주제의 다른 퀴즈</h2>
<ul>{others}</ul>
<p>매주 새로운 주제의 상식 퀴즈가 올라와요. 최고 기록은 지금 쓰는 기기의 브라우저에만 저장됩니다.</p>
'''
    open(f'{OUT}{n:02d}-{g["slug"]}.html', 'w').write(body)
    print(f'{n:02d}-{g["slug"]}.html')
