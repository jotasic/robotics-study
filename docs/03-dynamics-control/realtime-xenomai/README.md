# 실시간 제어 — Xenomai

> ⚠️ **Ubuntu 24.04 전용 파트.** macOS에서는 이론 학습만 가능.

## 배경: 왜 실시간이 필요한가
로봇의 서보 제어 루프(보통 1kHz 이상)는 "정해진 시간 안에 반드시 완료"되어야 한다.
일반 리눅스 커널은 스케줄링 지연(jitter)이 수 ms 이상이라 정밀 제어에 부적합.
해결책은 두 가지:
- **PREEMPT_RT**: 메인라인 커널 패치. 설치 간편, 지연 ~수십 µs.
- **Xenomai**: Co-kernel 구조. 설치 복잡하지만 지연 ~수 µs, 하드 실시간 보장.

## 학습 목표
- [ ] 실시간 개념 (hard vs soft real-time, jitter, determinism)
- [ ] Xenomai 아키텍처 (Cobalt core, Dovetail)
- [ ] Xenomai 3/4 설치 (커널 빌드 포함)
- [ ] 간단한 실시간 태스크 작성 (주기적 제어 루프)
- [ ] `latency` 툴로 지연 시간 측정·비교

## 참고
- Xenomai 공식: <https://xenomai.org>
- 현대로보틱스·두산로보틱스 등 국내 산업용 로봇 제어기 다수가 Xenomai 기반
