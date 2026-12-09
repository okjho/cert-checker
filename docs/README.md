# 비앤씨 해운항공 사이트 디자인 시안

| 폴더 | 내용 |
|---|---|
| `index.html` | 미리보기 화면 (디자인·페이지·데스크톱/모바일 전환) |
| `original/` | 현재 사이트를 그대로 복사한 사본 (비교용, 수정 안 함) |
| `b/` | 디자인 B · 어두운 남색 + 주황 포인트 새 디자인 |
| `c/` | 디자인 C · 대기업형. 스타일(`c.css`)과 화면 효과(`c.js`)를 처음부터 새로 작성. 기능·문구·3개 언어는 동일 |

## 공통 수정 (B·C)
- 하위 페이지 6개 상단 배경 사진이 안 나오던 원본 버그 수정 (이미지 경로)
- Pretendard 폰트 파일 직접 포함 (원본은 폰트 이름만 있고 파일을 안 불러와 기기마다 글꼴이 달랐음)
- 사진 정리: `consulting.webp` 위쪽 글자·왼쪽 다른 사진 조각, `hero.webp`·`cta-bg.webp` 아래쪽 점·오른쪽 밝은 줄 잘라냄
- 문의하기 폼이 실제로 메일을 보내도록 연결 (Web3Forms, 키는 `assets/js/site-config.js`에 입력)
- B는 `enhance.css`·`enhance.js`로, C는 `c.css`·`c.js`로 애니메이션·호버 효과 적용

## 디자인 B 추가 (`b/assets/css/theme-b.css`)
- 메인 상단: 사진 전체 + 어두운 오버레이, 흰 제목, 주황 버튼·배지
- 서비스 카드: 사진을 위로, 3일 운송 카드는 어두운 강조 카드
- 숫자 지표·다국어 패널·인용 패널을 어두운 톤으로
- 섹션 라벨을 알약 모양으로, 버튼을 둥글게

## 실제 도메인에 올릴 때
1. `b/` 또는 `c/` 중 고른 폴더 **안의 내용만** 서버 루트에 올립니다.
2. 모든 HTML의 `<meta name="robots" content="noindex, nofollow">` 줄을 **반드시 삭제**합니다.
   (미리보기가 검색엔진에 잡히지 않게 넣은 줄이라, 남겨 두면 실제 사이트가 검색에서 빠집니다.)
3. `assets/js/site-config.js`에 Web3Forms 키와 회사 연락처를 넣어야 문의 메일이 발송됩니다.

## GitHub Pages로 미리보기 배포
저장소 Settings → Pages → Build and deployment
- Source: **Deploy from a branch**
- Branch: `claude/dreamy-goodall-gfvuvh` / 폴더 `/docs` → Save

1~2분 뒤 `https://okjho.github.io/cert-checker/` 에서 열립니다.
