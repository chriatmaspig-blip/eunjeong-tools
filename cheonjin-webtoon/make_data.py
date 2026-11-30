# -*- coding: utf-8 -*-
"""기획집/1화 초안 -> episodes.json 생성기 (일회성 빌드 도구)"""
import json, re, pathlib

SRC = pathlib.Path('/workspace/academy_handoff_20261129')
plan = (SRC / '천진영수학원_교육웹툰_40편_기획집.md').read_text(encoding='utf-8')
post = (SRC / 'cheonjin_webtoon_ep01_post.md').read_text(encoding='utf-8')

# --- 40편 목록 표 파싱 ---
rows = re.findall(r'^\|\s*(\d{2})\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*$', plan, re.M)
assert len(rows) == 40, len(rows)

THEME_ID = {
    '초등 영어': 'eng',
    '초등 수학': 'math',
    '중등 내신': 'mid',
    '습관·철학': 'habit',
}

episodes = []
for no, title, keyword, theme in rows:
    n = int(no)
    episodes.append({
        'no': n,
        'theme': THEME_ID[theme.strip()],
        'title': title.strip(),
        'keyword': keyword.strip(),
        'status': 'planned',
        'image': None,
        'viewImage': None,
        'alts': [],
        'body': None,
        'hashtags': None,
        'note': '매일 메일로 이미지·본문을 받으면 이 카드가 자동으로 열립니다.',
    })

# --- 1화 본문 ---
# 주의(2026-11-29): 1화 본문은 이제 episodes.json에서 직접 관리한다.
#  - 학원법 4항목(명칭·등록번호·교습과목·교습비) 반영, '다음 화 예고'는 매 화 수신 시 맞춤
#  - 이 생성기를 다시 돌리면 위 수정이 되돌아가므로, 재생성 후에는 episodes.json의
#    episodes[0].body를 반드시 다시 확인할 것.
body = post.split('## 본문', 1)[1].split('## 해시태그', 1)[0]
body = body.replace('---', '')
# 이미지 삽입 안내 줄은 복사 본문에서 제거 (블로그에 그대로 올라가지 않도록)
body = re.sub(r'^\[여기에 웹툰 이미지.*?\]\s*$', '', body, flags=re.M)
body = body.replace('제2동3322호', '제2동 13322호')
# 네이버 블로그에 붙여넣으면 **가 그대로 보이므로 마크다운 강조 기호를 제거
body = body.replace('**', '')
body = body.replace('제2동 13322호', '제2동 13322호')
body = body.strip('\n')
body = re.sub(r'\n{3,}', '\n\n', body)

# 제목 후보
titles = re.findall(r'^\d\.\s*(?:\*\*)?(.+?)(?:\*\*)?\s*(?:← 추천)?\s*$', post.split('## 제목', 1)[1].split('## 본문', 1)[0], re.M)
titles = [t.replace('**', '').strip() for t in titles if t.strip()]

hashtags = post.split('## 해시태그', 1)[1].strip()
hashtags = '\n'.join(l for l in hashtags.splitlines() if l.strip().startswith('#'))

episodes[0].update({
    'status': 'done',
    'image': 'assets/cheonjin_webtoon_ep01.png',
    'viewImage': 'assets/ep01_view.jpg',
    'alts': titles,
    'body': body,
    'hashtags': hashtags,
    'note': '1화 완성본 · 이미지·본문·해시태그 바로 복사 가능',
})

schedule_days = [
    ('2026-11-30', 1, 11), ('2026-12-01', 2, 12), ('2026-12-02', 3, 13),
    ('2026-12-03', 4, 14), ('2026-12-04', 5, 15), ('2026-12-07', 6, 16),
    ('2026-12-08', 7, 17), ('2026-12-09', 8, 18), ('2026-12-10', 9, 19),
    ('2026-12-11', 10, 20), ('2026-12-14', 21, 31), ('2026-12-15', 22, 32),
    ('2026-12-16', 23, 33), ('2026-12-17', 24, 34), ('2026-12-18', 25, 35),
    ('2026-12-21', 26, 36), ('2026-12-22', 27, 37), ('2026-12-23', 28, 38),
    ('2026-12-24', 29, 39), ('2026-12-25', 30, 40),
]

data = {
    'academy': {
        'name': '천진영수학원',
        'nameFull': '천진초등영수학원',
        'director': '은정T',
        'phone': '010-2990-4301',
        'regNo': '제2동 13322호',
        'region': '대전 중구 유천동·태평동',
        'schools': '태평초·원평초·유천초·버드내초·태평중',
        'homepage': 'https://chriatmaspig-blip.github.io/eunjeong-tools/cheonjin/',
        'blog': '',
    },
    'themes': [
        {'id': 'eng', 'name': '초등 영어', 'full': '초등 영어 · 파닉스·문법 구멍', 'range': [1, 10], 'color': '#3F7D8C', 'soft': '#E6F1F3'},
        {'id': 'math', 'name': '초등 수학', 'full': '초등 수학 · 연산·분수·문장제', 'range': [11, 20], 'color': '#9A7B3F', 'soft': '#F6EEDC'},
        {'id': 'mid', 'name': '예비중1·중등', 'full': '예비중1 · 중등 내신 실전', 'range': [21, 30], 'color': '#4C5A87', 'soft': '#E9ECF6'},
        {'id': 'habit', 'name': '습관·철학', 'full': '공부 습관 · 1:1 첨삭 철학', 'range': [31, 40], 'color': '#8C6B62', 'soft': '#F5EAE6'},
    ],
    'schedule': [
        {'day': i + 1, 'date': d, 'slots': [{'slot': '오전', 'no': am}, {'slot': '오후', 'no': pm}]}
        for i, (d, am, pm) in enumerate(schedule_days)
    ],
    'episodes': episodes,
}

out = pathlib.Path('/workspace/build/cheonjin-webtoon/episodes.json')
out.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf-8')
print('written', out, len(episodes), 'episodes')
print('titles:', titles)
print('body chars:', len(body))
print(body[-420:])
