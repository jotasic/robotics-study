# Phase 3 — 동역학 & 제어 (Dynamics & Control)

> "로봇이 주어진 궤적을 실제로 따라가게 만드는 법" 을 다룹니다.
> 기구학은 **기하학(질량·힘 무시)**, 동역학은 **뉴턴/라그랑주 기반으로 힘·토크와 운동의 관계** 를 기술.
> 마지막에는 이를 **실시간 제어 루프**로 돌리는 시스템 공학까지 이어짐.

---

## 📌 학습 목표

- [ ] 라그랑주 방정식으로 1-link / 2-link 매니퓰레이터의 동역학 모델 유도
- [ ] **관성행렬 `M(q)`, 코리올리·원심력 `C(q, q̇)`, 중력 `g(q)`** 의 역할 설명 가능
- [ ] **순동역학(Forward Dynamics)** 과 **역동역학(Inverse Dynamics)** 차이 이해
- [ ] PID 제어기 직접 구현, P/I/D 각 항의 의미 설명
- [ ] **Computed Torque Control(CTC)** = 비선형 제어 + 피드백 선형화의 대표 예
- [ ] 3차/5차 다항식, 사다리꼴 속도, 시간 최적 궤적 계획
- [ ] **제어 루프 주기(1kHz급)** 와 실시간 보장의 필요성 이해
- [ ] (선택, Ubuntu) Xenomai 또는 PREEMPT_RT로 실시간 태스크 작성

---

## 🗺️ 하위 주제

### 1. 강체 동역학 기초 (3~4일)
- 뉴턴-오일러 방식 (재귀적, 효율적)
- **라그랑주 방식** `L = T - V`, `d/dt(∂L/∂q̇) - ∂L/∂q = τ` (개념적으로 깔끔)
- 매니퓰레이터 표준형:  **`M(q) q̈ + C(q, q̇) q̇ + g(q) = τ`**
  - `M(q)`: 대칭 양정 관성행렬 — 조인트 가속과 토크를 연결
  - `C(q, q̇) q̇`: 코리올리/원심력 — 속도에 비례한 커플링 토크
  - `g(q)`: 중력 토크
- **순동역학** `q̈ = M^{-1}(τ - Cq̇ - g)` — 시뮬레이션 / `odeint` 적분
- **역동역학** `τ = M q̈ + Cq̇ + g` — 제어기에서 피드포워드로 사용

### 2. 제어 이론 기본 (3~5일)

- **오픈루프 vs 클로즈드루프**
- **PID 제어**: 실전 로봇 조인트 제어의 90%. 각 항 직관
  - P: 즉시 반응, 정상상태 오차 남음
  - I: 정상상태 오차 제거, 위상 지연 / 와인드업
  - D: 예측/감쇠, 노이즈 증폭
- **튜닝 기법**: Ziegler–Nichols, 수동 조정, 최근 방식(relay feedback, AMIGO)
- **안정성**: 극점 배치(pole placement), 라우스-후르비츠(Routh–Hurwitz), 근궤적
- **주파수 응답**: 보드 선도, 위상여유/이득여유

### 3. 로봇 제어 구조 (2~3일)
- **독립관절 PD + 중력보상**: 가장 실용적인 베이스라인
- **Computed Torque Control (CTC)**: `τ = M(q)(q̈_d + K_v ė + K_p e) + Cq̇ + g`
- **임피던스/어드미턴스 제어**: 로봇과 환경 사이의 가상 스프링-댐퍼
- **포스/힘 제어 (force control)**: 그리퍼, 조립 작업

### 4. 궤적 계획 (2~3일)
- 관절공간(joint space) vs 작업공간(task space) 궤적
- **3차 다항식** (위치/속도 연속) — 가속도 불연속
- **5차 다항식** (위치/속도/가속도 연속)
- **사다리꼴 속도 프로파일 (trapezoidal velocity)** — 산업계 표준
- **S-curve** (저크 제한 — jerk-limited) — 매끄러운 정지/출발
- **시간 최적 궤적** (TOPP-RA, 속도·토크 제약 하에서 최소 시간)

### 5. 실시간 제어 (Ubuntu 전용) → `realtime-xenomai/`
산업용 로봇의 조인트 제어 루프는 **1~4 kHz**로 돌아야 하며 **타이밍 미스는 곧 성능 저하/진동**.
일반 리눅스 커널은 지연(jitter)이 수 ms 이상이라 부적합 → `PREEMPT_RT` 또는 `Xenomai` 필요.
자세한 내용은 [`realtime-xenomai/README.md`](./realtime-xenomai/README.md) 참고.

---

## 🧪 실습 체크리스트

`notebooks/03_dynamics_*.ipynb`로 다음을 돌려본다.

- [ ] 1-link 진자(단순 중력 시스템) 라그랑주 유도 → `scipy.integrate.odeint`로 시뮬레이션
- [ ] 2-link 평면 팔의 `M, C, g` 심볼릭 유도(`sympy`) → 수치 함수로 변환
- [ ] 순동역학 시뮬레이션 + matplotlib 애니메이션
- [ ] 2-link 팔에 PD + 중력보상 적용해 목표 자세 수렴 확인
- [ ] CTC 구현 → 목표 궤적 추종 오차 비교 (PD vs CTC)
- [ ] 3차/5차 다항식 궤적 생성 함수 (`robotics_lib.trajectory`)
- [ ] 사다리꼴 속도 프로파일 구현 + 각 구간 시간 계산
- [ ] (BONUS) `modern_robotics` 패키지의 `ForwardDynamics`/`InverseDynamics`와 결과 대조
- [ ] (BONUS, Ubuntu) `cyclictest`로 일반 커널 vs PREEMPT_RT 지연 비교

---

## 📖 참고 자료

### 🎥 영상 / 강의
- **Modern Robotics Coursera (Lynch)**
  - Course 3: Robot Dynamics — <https://www.coursera.org/learn/robotdynamics>
  - Course 4: Robot Motion Planning & Control — <https://www.coursera.org/learn/modernrobotics-course4>
- **Brian Douglas — _Control Systems Lectures_** (YouTube)
  - <https://www.youtube.com/@BrianBDouglas>
  - 제어 직관 회복에 최고. 특히 PID/Bode/루트로커스 시리즈
- **MATLAB Tech Talks — PID Controller Explained**: <https://www.mathworks.com/videos/understanding-pid-control-part-1-what-is-pid-control--1527089264373.html>

### 📚 교재
- **Modern Robotics** (Lynch & Park) — **Chapter 8 (Dynamics of Open Chains), 11 (Robot Control)**
- **Craig, _Introduction to Robotics_** — Chapter 6 (Manipulator Dynamics), 9 (Linear Control), 10 (Nonlinear Control), 11 (Force Control)
- **Spong, Hutchinson, Vidyasagar, _Robot Modeling and Control_** — 제어 챕터가 매우 친절
- **Khalil & Dombre, _Modeling, Identification and Control of Robots_**
- **Karl Åström & Richard Murray, _Feedback Systems: An Introduction for Scientists and Engineers_** (무료)
  - <https://fbswiki.org/wiki/index.php/Main_Page>
- **Franklin, Powell, Emami-Naeini, _Feedback Control of Dynamic Systems_** — 제어공학 표준 교재

### 🧾 논문 / 노트
- **PID Without a PhD** (Tim Wescott)
  - <https://www.embedded.com/pid-without-a-phd/>
  - 임베디드 엔지니어용 PID 입문의 고전
- **Siciliano, _Kinematic Control of Redundant Robot Manipulators: A Tutorial_** (1990)
- **Hogan, _Impedance Control: An Approach to Manipulation_** (1985) — 임피던스 제어 원논문

### 🛠️ 라이브러리 / 도구
- **`sympy`**: 라그랑주 유도 심볼릭 계산
- **`scipy.integrate.solve_ivp` / `odeint`**: 동역학 시뮬레이션
- **`modern_robotics` (Python)**: `ForwardDynamics`, `InverseDynamics` 직접 비교
- **`roboticstoolbox-python`**: `rne` (재귀적 뉴턴-오일러) 제공
- **`control` (Python Control Systems Library)**: <https://python-control.readthedocs.io/>
  - 보드 선도, 루트로커스, 상태공간 설계
- **MATLAB Control System Toolbox** (가능하면 비교용으로)
- **Gazebo / MuJoCo / PyBullet / Drake**: 풀 동역학 시뮬레이터

### 🇰🇷 한국어
- 정슬, *로보틱스* — 동역학/제어 챕터
- 표윤석, *ROS 로봇 프로그래밍* — ros2_control 기반 제어 부분
- 이상문, *로봇제어* (교문사)

---

## ⚠️ 자주 겪는 함정

- **단위 혼동**: SI 단위(`N·m`, `rad`, `kg·m²`) 고정. URDF의 `<inertia>` 값은 질량관성모멘트임에 주의.
- **컴퓨터 시뮬레이션에서 "잘 되는" 제어기**: 실기에서는 센서 노이즈·지연·백래시·마찰·모터 포화로 박살 남. 항상 **마찰/지연/노이즈를 넣은 상태로 튜닝**.
- **PID의 적분 와인드업**: 액추에이터 포화 시 적분항이 무한정 쌓임 → anti-windup 필수.
- **D항의 노이즈 증폭**: 생 미분 대신 **저역필터된 미분** 또는 `setpoint weighting` 사용.
- **제어 주기 들쭉날쭉**: 주기 `Δt`가 흔들리면 D/I항이 왜곡 → 실시간 커널이 필요한 이유.
- **시뮬 시간과 벽시계 혼동**: 시뮬레이션에서 "1초"가 벽시계 "0.1초"면 제어 이득이 전혀 다르게 동작. 동기화 확인.

---

## 🔗 다음 단계

동역학 시뮬레이션이 돌고 제어기가 궤적을 따라가면 Phase 4에서 **ROS2(`ros2_control`, MoveIt2, Gazebo)**
프레임 위에 얹어 실기·시뮬 양쪽에서 굴리는 단계로 진입.

## 노트
- (학습하면서 여기 추가)
