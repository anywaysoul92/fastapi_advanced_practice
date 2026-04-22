# 🩺 AI 기반 건강 위험 예측 API (Risk Predict)

FastAPI와 OpenAI LLM을 결합하여 사용자의 건강 프로필을 이용해 상태를 분석하고, 당뇨, 고혈압 발생 가능성을 예측하는 백엔드 시스템입니다.

## 🚀 주요 기능
* **사용자 인증 시스템**: `JWT` 기반의 로그인 및 `bcrypt` 비밀번호 해싱을 통한 보안 강화.
* **건강 프로필 관리**: 사용자의 나이, 키, 몸무게, 흡연 여부, 운동 횟수/주 
* **AI 위험도 예측**: `GPT-5-mini` API를 연동하여 개인별 맞춤형 당뇨 및 고혈압 위험도 리포트 생성. (user_id, 당뇨가능성, 고혈압 가능성 예측 수치 (0~1 사이의 값), 모델 버전, 시간 으로 구성)
* **비동기 인프라**: `SQLAlchemy` 및 `aiosqlite`를 활용한 효율적인 비동기 데이터 처리.

## 🛠 기술 스택
* **Framework**: FastAPI
* **Database**: SQLite (SQLAlchemy ORM)
* **AI Integration**: OpenAI API (GPT-5-mini)
* **Authentication**: PyJWT, Passlib (bcrypt)
* **DevOps**: GitHub, Virtual Environment

## 📂 프로젝트 구조
```text
risk_predict/
├── auth/           # JWT 인증 및 보안 모듈
├── database/       # DB 연결 및 비동기 초기화(init_db), 없다면 생성
├── prediction/     # LLM 연동 프롬프트 및 예측 로직
├── user/           # 유저 계정 및 건강 프로필 관리 
|                     (회원가입,로그인, 건강 프로필 생성, 당뇨, 고혈압 위험도
|                      예측 API로 구성)
├── main.py         # 애플리케이션 진입점
└── .env            # (미포함) API 키 및 환경 변수 설정 파일