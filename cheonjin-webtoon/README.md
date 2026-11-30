# 천진영수학원 교육 4컷 웹툰 40편 — 블로그 업로드 웹앱

아이폰 사파리 기준으로 만든 **원클릭 블로그 업로드** 화면입니다.
배포 주소: **https://chriatmaspig-blip.github.io/eunjeong-tools/cheonjin-webtoon/**

- 진행률(완료 n/40)과 **오늘 할 웹툰**(20일 발행 캘린더 기준)을 상단에 표시
- 회차 필터: 전체 / 초등 영어 / 초등 수학 / 예비중1·중등 / 습관·철학
- 완성 회차 카드: 웹툰 크게 보기 + 이미지 저장, 제목 복사(대안 제목 포함), 본문 복사, 해시태그 복사, 업로드 완료 체크
- 업로드 완료 체크는 브라우저 `localStorage`(`cheonjin.webtoon.v1`)에 저장 — 기기별로 남습니다

## 파일

| 파일 | 설명 |
|---|---|
| `index.html` | 화면 전체(단일 파일, 빌드 없음) |
| `episodes.json` | **데이터 전부** — 학원 정보(전화·등록번호), 테마, 발행 캘린더, 40편 목록/본문 |
| `assets/cheonjin_webtoon_ep01.png` | 1화 원본 이미지(저장·업로드용) |
| `assets/ep01_view.jpg` | 1화 화면 표시용 경량 이미지 |
| `make_data.py` | 기획집 md → `episodes.json` 생성기(1회용, 로컬 빌드용) |

## 매일 새 회차 추가하는 법

`episodes.json`의 `episodes` 배열에서 해당 회차 객체만 채우면 카드가 자동으로 열립니다.

```json
{
  "no": 2,
  "theme": "eng",
  "title": "에이비씨는 아는데 cat을 못 읽는 아이, 이름과 소리를 구분해야 합니다",
  "keyword": "태평초 영어",
  "status": "done",
  "image": "assets/cheonjin_webtoon_ep02.png",
  "viewImage": "assets/ep02_view.jpg",
  "alts": ["추천 제목 1안", "대안 제목 2안", "대안 제목 3안"],
  "body": "본문 전체(줄바꿈은 \\n)",
  "hashtags": "#태그 #태그",
  "note": ""
}
```

- `status`: `done`(복사 버튼 표시) / `planned`(예정 카드)
- 이미지 파일은 `assets/`에 넣고 파일명을 `cheonjin_webtoon_ep02.png` 형식으로 통일
- 본문 첫 줄·끝줄의 안내 문구는 복사본에 그대로 들어가므로 넣지 않는다

## 상담 번호·등록번호 바꾸기

`episodes.json` 최상단 `academy`에서 한 번만 고치면 됩니다.

```json
"academy": { "phone": "010-2990-4301", "regNo": "제2동 13322호", ... }
```

단, **이미 만들어진 본문 문자열 안의 번호**는 별도로 바꿔야 합니다(본문은 발행 시점 문구 그대로 보관).
