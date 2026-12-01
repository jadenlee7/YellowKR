<p align="center">
  <img src="docs/brand/coineasy-logo-oct.svg" alt="CoinEasy" width="280">
</p>

# Yellow Korea Bot · 옐로우 코리아 봇

**한국어** · **English**

CoinEasy가 운영하는 옐로우 코리아 텔레그램 봇입니다. 공지방: https://t.me/YellowKorea_ann · 채팅방: https://t.me/YellowKorea_chat

Yellow Korea Telegram bot operated by CoinEasy. Announcements: https://t.me/YellowKorea_ann · Chat: https://t.me/YellowKorea_chat

[웹사이트](https://www.coineasy.xyz/) · [인사이트](https://insights.coineasy.xyz/) · [배우기](https://learn.coineasy.xyz/) · [X](https://x.com/Coiniseasy) · [텔레그램](https://t.me/coiniseasy) · [YouTube](https://www.youtube.com/@CoinEasy)

---

# Yellow Korea Bot

Yellow Network 한국 커뮤니티를 위한 텔레그램 봇입니다.

## 기능

- **스팸 방지**: 에어드랍/피싱/사칭/도배/대량 멘션 등을 점수 기반으로 탐지해
  삭제·경고하고, 반복 위반자는 일정 시간 뮤트 (그룹 관리자 권한 필요)
- **Yellow 관련 메시지만 답장**: 그룹에서는 Yellow 관련 내용·봇 멘션·봇 답글에만
  반응 (모든 메시지에 답하지 않아 채팅방이 깔끔)
- **리더보드 & 데일리 리포트**: 멤버별 활동량, 화제 키워드, 유저 질문, 스팸 차단 수를
  집계해 매일 운영자에게 개인 DM으로 요약 보고 (Claude가 다음에 올릴 정보 메시지도 제안)
- **간간히 정보 제공**: 자동 정보 포스팅은 하루 2~3회로 제한하고, 사람들이 실제로
  대화 중일 때만 발송 (봇이 혼자 떠드는 상황 방지)
- **트위터 스크래핑**: `@yellow` + `@Yellow__Korea` 트윗 → 채팅방/구독자 자동 전달
- **AI 챗봇**: Claude AI로 Yellow 정보 제공

## 명령어

| 명령어 | 설명 |
|--------|------|
| `/start` | 봇 시작 (자동 구독) |
| `/about` | Yellow Network 소개 |
| `/links` | 공식 링크 모음 |
| `/subscribe` | 트윗 알림 구독 |
| `/unsubscribe` | 트윗 알림 해제 |
| `/latest` | 최근 트윗 보기 |
| `/top` | 활동 리더보드 (오늘) |
| `/help` | 도움말 |
| `/myid` | 내 텔레그램 ID 확인 |
| `/stats` | 오늘 통계 (운영자) |
| `/report` | 활동 요약 DM (운영자) |

## 운영자 설정

데일리 요약 DM을 받으려면 운영자 ID를 등록해야 합니다.

1. 봇에게 1:1(개인 채팅)로 `/myid` 전송 → 본인 텔레그램 숫자 ID 확인
2. 환경 변수 `OWNER_TELEGRAM_ID` 에 그 값 설정
3. 봇이 그룹에서 메시지 삭제/뮤트를 하려면 **그룹 관리자**로 추가하고
   "메시지 삭제"·"사용자 제한" 권한을 부여하세요.

## Railway 배포

Railway Dashboard에서 환경 변수 설정:

| 변수 | 설명 |
|------|------|
| `TELEGRAM_BOT_TOKEN` | @BotFather 발급 토큰 |
| `ANTHROPIC_API_KEY` | Anthropic Claude API 키 |
| `TWITTER_USERNAME` | 스크래핑할 트위터 계정 (기본: Yellow__Korea) |

## 로컬 실행

```bash
cp .env.example .env
pip install -r requirements.txt
python main.py
```

## 자동화

| 기능 | 주기 |
|------|------|
| 트윗 스크래핑 | 5분 |
| 자동 정보 포스팅 | 하루 2~3회 (활동 시에만) |
| 데일리 리포트 DM | 매일 오전 9시 (KST) |
| 스팸 모니터링 / AI 대화 | 실시간 |

> 활동 데이터(`data/stats.json`)는 컨테이너 재시작 시 사라지므로, Railway에서는
> `data/` 경로에 볼륨을 마운트하면 리더보드가 누적 유지됩니다.

## 공식 채널

- Twitter/X: https://x.com/Yellow__Korea
- Telegram 공지방: https://t.me/YellowKorea_ann
- Telegram 채팅방: https://t.me/YellowKorea_chat
