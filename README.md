# WCAI Lab Website

호서대학교 무선통신 및 인공지능 연구실 (Wireless Communication & AI Laboratory) 홈페이지

## 구조

```
wcai-lab-website/
├── index.html              # 메인 페이지
├── css/
│   └── style.css          # 스타일시트
├── js/
│   └── main.js            # JavaScript
├── images/
│   └── hoseo-logo.png     # 호서대 로고 (추가 필요)
└── pages/
    ├── members.html       # 구성원 페이지
    ├── publications.html  # 논문/저서 페이지
    ├── research.html      # 연구 분야 페이지
    ├── projects.html      # 프로젝트 페이지
    ├── news.html          # 소식 페이지
    └── contact.html       # 연락처 페이지
```

## GitHub Pages 배포 방법

1. GitHub에 `wcai-lab.github.io` 이름으로 새 리포지토리 생성
2. 이 폴더의 모든 파일을 리포지토리에 업로드
3. Settings > Pages에서 Branch를 `main`으로 설정
4. 몇 분 후 `https://wcai-lab.github.io`에서 사이트 확인

## 커스터마이즈

### 이미지 추가
- `images/` 폴더에 호서대학교 로고 파일을 `hoseo-logo.png`로 저장
- 연구실 사진, 구성원 사진 등을 추가하고 HTML에서 참조

### 내용 수정
- 각 HTML 파일을 열어 실제 정보로 업데이트
- 구성원 정보: `pages/members.html`
- 논문 정보: `pages/publications.html`
- 프로젝트 정보: `pages/projects.html`
- 소식: `pages/news.html`

### 스타일 변경
- `css/style.css`의 `:root` 변수를 수정하여 색상 테마 변경
- `--primary-color`: 메인 색상 (기본: #2563eb - 파란색)
- `--secondary-color`: 보조 색상

## 기능

- 반응형 디자인 (모바일/태블릿/데스크톱)
- 부드러운 스크롤 애니메이션
- 모바일 메뉴 (햄버거 메뉴)
- Google Maps 연동

## 연락처

- 교수: 임태호
- 이메일: taehoim@hoseo.edu
- 전화: 041-540-9642

---

© 2024 WCAI Lab, Hoseo University
