# Phase 2 — 기구학 (Kinematics)

> "관절 각도가 주어졌을 때 엔드이펙터는 어디에 있는가(FK)" 와 그 반대(IK)를 다룹니다.
> Phase 1의 동차변환을 **여러 개 직렬로 이어 붙이는** 것이 핵심.

---

## 📌 학습 목표

- [ ] DH(Denavit-Hartenberg) 파라미터로 임의의 직렬 매니퓰레이터를 기술할 수 있음
- [ ] 2-link / 3-link 평면 로봇의 **정기구학**을 손으로 풀고 파이썬으로 구현
- [ ] 같은 로봇의 **역기구학**을 기하학적 해법으로 풀고, 해가 여러 개(elbow up/down)인 이유 설명
- [ ] 자코비안(Jacobian)을 유도하고, 이것이 속도 사상(joint vel → end-effector vel)임을 이해
- [ ] **특이점(singularity)** 과 **가조작성(manipulability)** 의 의미
- [ ] 수치 IK (Jacobian pseudo-inverse, damped least squares) 구현
- [ ] 6-DOF UR5 / PUMA560 수준에서 FK/IK 코드가 돌아감

---

## 🗺️ 학습 순서

### 1. 로봇 모델링 (2~3일)

- **링크(link)** 와 **조인트(joint, revolute/prismatic)** 로 구성
- 각 링크마다 **프레임**을 어떻게 붙이느냐가 규약 문제 → DH가 등장
- **Standard DH (Craig 책)** vs **Modified DH (Craig 책 후반/ROS)** — 둘 다 존재, 헷갈리므로 한쪽 고정 추천
  - 일반적으로 **Modified DH**가 ROS/URDF와 더 친하다
- 대안 표현: **PoE(Product of Exponentials)** — Modern Robotics의 표준 방식, 리군 기반이라 깔끔

| 표현 | 장점 | 단점 |
|---|---|---|
| DH (Craig) | 역사적으로 표준, 산업계 호환 | 규약이 두 가지, 평행축 특이케이스 까다로움 |
| PoE (Lynch/Park) | 리군 기반 통일된 기술, 평행축 OK | 학습 초기 추상도 높음 |
| URDF (ROS) | XML로 링크·조인트·메쉬 함께 기술 | 매뉴얼로 채우기 지루 |

### 2. 정기구학 (Forward Kinematics) (2~3일)

**핵심 아이디어**: 각 조인트마다 동차변환 `T_i^{i-1}(q_i)`를 만들고 직렬 곱.

`T_n^0(q) = T_1^0(q_1) · T_2^1(q_2) · ... · T_n^{n-1}(q_n)`

**실습**
- 2-link 평면 팔 (해석해 존재)
- 3-link 평면 팔 (자코비안 연습용 단골)
- UR5 (6-DOF, Universal Robots 공개) — DH 표는 <https://www.universal-robots.com/articles/ur/application-installation/dh-parameters-for-calculations-of-kinematics-and-dynamics/>

### 3. 자코비안 & 특이점 (2~3일)

**자코비안 `J(q)`**: `ẋ = J(q) q̇` — 조인트 속도 → 엔드이펙터(선속도+각속도) 속도의 선형 사상.

- 유도 방법 1: `∂FK/∂q` 미분
- 유도 방법 2: 기하학적 자코비안 (revolute: `[z_i × (p_e - p_i); z_i]`, prismatic: `[z_i; 0]`)
- **특이점**: `det(J) = 0` 또는 `rank(J) < 6` → 어떤 방향으로는 엔드이펙터 속도를 못 냄
  - 경계 특이점 (팔 완전히 펴짐)
  - 내부 특이점 (관절들이 정렬)
- **가조작성 지표(manipulability)**: `w(q) = sqrt(det(J J^T))` — 크면 움직이기 좋은 자세

### 4. 역기구학 (Inverse Kinematics) (3~5일, 가장 어려움)

**목표**: 원하는 엔드이펙터 자세 `T_d`가 주어졌을 때 조인트 각 `q`를 구하기.

- **해석해(Analytical IK)**
  - 구면 손목(spherical wrist, 마지막 3축이 한 점에서 교차)을 가진 6-DOF 팔은 위치·자세를 분리하여 닫힌형 해 존재
  - PUMA560, UR5, ABB IRB 6600 등 대부분 산업용 팔이 해당
  - 해는 보통 최대 8개 (elbow up/down × shoulder left/right × wrist flip) → **해 선택 전략** 필요
- **수치해(Numerical IK)**
  - **자코비안 역 (`q̇ = J^{-1} ẋ`)**: 가장 단순, 특이점에서 폭발
  - **자코비안 전치 (Jacobian transpose)**: 저렴, 수렴 느림
  - **의사역행렬(Pseudo-inverse, `J^+`)**: 과결정/부결정 모두 처리
  - **Damped Least Squares (DLS, Levenberg–Marquardt)**: 특이점에서도 안정 — 실전에서 가장 많이 씀
- **고급 기법**: SQP, CCD, FABRIK, 학습 기반(IK Networks) — 필요 시 맛보기

**실습**
- 2-link 평면 팔: `q1, q2`에 대한 해석해 유도 → 두 해(elbow up/down) 시각화
- 3-link 평면 팔: DLS로 수치 IK 구현
- UR5: `ikpy` 또는 `modern_robotics`로 검증

---

## 🧪 실습 체크리스트

- [ ] DH 테이블 → 동차변환 생성 함수 구현 (`robotics_lib.kinematics.dh_transform`)
- [ ] 2-link 평면 팔 FK 구현 + 작업공간(workspace) 플롯
- [ ] 기하학적 IK로 2-link 해 두 개(elbow up/down) 구해 비교
- [ ] 기하학적 자코비안 계산 + 랜덤 자세에서 수치 미분 `J_num`과 비교
- [ ] DLS로 3-link 팔 IK 수렴 궤적 시각화 (특이점 근처 동작 포함)
- [ ] UR5 또는 Franka Panda URDF 불러와 `ikpy`로 FK/IK (BONUS)

---

## 📖 참고 자료

### 🎥 영상
- **Kevin Lynch, _Modern Robotics_ Coursera**: <https://www.coursera.org/specializations/modernrobotics>
  - Course 1 (Foundations) → Course 2 (Kinematics) 가 Phase 2 코어
- **Peter Corke, _Robotics, Vision, and Control_ lectures (QUT)**: YouTube 채널에 무료 공개

### 📚 교재
- **Modern Robotics** (Lynch & Park) — Chapter 4~6 (Forward/Inverse Kinematics, Velocity Kinematics)
- **Craig, _Introduction to Robotics_** — Chapter 3~5 (Manipulator Kinematics, Inverse Manipulator Kinematics, Jacobians)
- **Spong, Hutchinson, Vidyasagar, _Robot Modeling and Control_** — 학교에서 많이 쓰는 교재
- **Siciliano et al., _Robotics: Modelling, Planning and Control_** — 유럽 계열 매니퓰레이터 교재

### 🧾 문서/튜토리얼
- **Samuel Buss, _Introduction to Inverse Kinematics with Jacobian Transpose, Pseudoinverse and Damped Least Squares methods_** (2004)
  - <https://mathweb.ucsd.edu/~sbuss/ResearchWeb/ikmethods/iksurvey.pdf>
  - 수치 IK 방법 비교의 고전
- **UR 공식 DH 파라미터**: <https://www.universal-robots.com/articles/ur/application-installation/dh-parameters-for-calculations-of-kinematics-and-dynamics/>
- **ROS REP 103 (좌표계 규약)**: <https://ros.org/reps/rep-0103.html>
- **ROS REP 105 (로봇 좌표계)**: <https://ros.org/reps/rep-0105.html>

### 🛠️ 라이브러리 / 도구
- **`modern_robotics` (Python/MATLAB)**: <https://github.com/NxRLab/ModernRobotics> — Lynch 교재 공식 구현
- **`ikpy`**: <https://github.com/Phylliade/ikpy> — URDF 로드 + 수치 IK, 학습용으로 적당
- **`roboticstoolbox-python` (Peter Corke)**: <https://github.com/petercorke/robotics-toolbox-python> — 풍부한 로봇 모델 내장
- **KDL (Orocos Kinematics and Dynamics Library)**: ROS에서 많이 쓰이는 C++ 엔진
- **IKFast (MoveIt)**: 해석 IK 자동 생성기 — <https://moveit.ros.org/documentation/concepts/#ikfast>
- **URDF 뷰어**: `urdf-viz`, RViz2, [URDF Playground](https://gkjohnson.github.io/urdf-loaders/javascript/example/bundle/)

### 🇰🇷 한국어
- 표윤석, *ROS 로봇 프로그래밍* — DH 파라미터 챕터
- 정슬, *로보틱스* (홍릉과학출판사)

---

## ⚠️ 자주 겪는 함정

- **DH 규약 혼동**: Craig의 standard vs modified 두 정의가 공존. 처음에는 **모든 예제를 같은 규약으로** 통일.
- **라디안 vs 도(degree)**: 내부 계산은 전부 라디안으로. 시각화·UI 입력 단계에서만 변환.
- **자세 오차 정의**: 위치는 벡터차면 되지만, **자세 오차**는 `R_d R^T`의 로그(`log(R_err)`)로 표현 — 단순히 오일러 뺄셈 금지.
- **IK 해의 다중성**: "답이 하나"라고 가정하면 안 됨. 이전 자세와 가까운 해를 고르는 등 선택 정책 필요.

---

## 🔗 다음 단계

FK/IK가 돌아가면 Phase 3에서 **시간에 따라 조인트 궤적을 만들고 동역학·제어기로 따라가게** 하는 단계로 이동.

## 노트
- (학습하면서 여기 추가)
