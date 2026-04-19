# Phase 1 — 수학 기초

> 로봇공학의 모든 이후 단계(기구학·동역학·제어·ROS2 프레임)의 기반이 되는 수학을 정리합니다.
> **"강체가 3차원 공간에서 어떻게 위치·자세를 가지며 변환되는가"** 를 수학적으로 다룰 수 있게 되는 것이 목표.

---

## 📌 학습 목표

- [ ] 선형대수 핵심 개념(벡터·행렬·기저·고유값) 감각적으로 복원
- [ ] 회전을 표현하는 4가지 방법(회전행렬 / 오일러각 / 축각 / 쿼터니언)의 관계 이해
- [ ] 짐벌락(gimbal lock)이 왜 발생하는지, 어떻게 피하는지 설명 가능
- [ ] 동차좌표(homogeneous coordinate)로 회전+평행이동을 한 번에 표현
- [ ] SO(3), SE(3)가 "군(group)"이라는 의미를 가볍게라도 이해
- [ ] `numpy`로 위 변환을 직접 구현해 보고 `scipy.spatial.transform.Rotation`과 결과 대조

---

## 🗺️ 학습 순서

### 1. 선형대수 복습 (1~2일)
목적: "왜 회전이 행렬 곱이고, 왜 그게 좌표계 변환과 같은가"를 받아들일 준비.

- 벡터 공간, 기저, 좌표 표현
- 행렬 곱의 기하학적 의미 (선형 변환)
- 내적·외적의 기하학적 의미
- 직교행렬(orthogonal matrix)과 `R^T R = I`, `det(R) = 1`
- 고유값/고유벡터 (회전축이 곧 고유벡터 = 1)

> 💡 **3Blue1Brown _Essence of Linear Algebra_** 시리즈를 1.5배속으로 한 번 훑으면 직관 회복에 최고.

### 2. 회전 표현 (2~3일)

| 표현 | 파라미터 수 | 장점 | 단점 |
|---|---|---|---|
| 회전행렬 (Rotation Matrix) | 9 (제약 6개) | 조합·적용 간단 | 파라미터 과다 |
| 오일러각 (Euler Angles) | 3 | 직관적 | **짐벌락**, 순서 의존 |
| 축각 (Axis-Angle / Rodrigues) | 4 (축 3 + 각 1) | 보간 쉬움 | 조합 복잡 |
| 쿼터니언 (Quaternion) | 4 | 짐벌락 없음, 보간 안정(slerp) | 직관이 약함 |

**핵심 실습**
- 2축 회전을 오일러(ZYX)로 표현했을 때 짐벌락 재현
- 같은 회전을 쿼터니언으로 표현하고 두 표현 간 변환
- `scipy.spatial.transform.Rotation`으로 검증

### 3. 동차변환 (Homogeneous Transformation) (1~2일)

- `T = [[R, p], [0, 1]]` 형태의 4×4 행렬로 회전+평행이동을 **한 번에** 표현
- `T_A^B` 표기법 (프레임 B 기준 프레임 A의 pose)
- 변환 합성 `T_A^C = T_A^B · T_B^C`
- 역변환: `T^{-1} = [[R^T, -R^T p], [0, 1]]`

### 4. (선택) 리군 맛보기 (1일)
`SO(3)`, `SE(3)`는 곱셈에 대해 닫힌 "군(group)"이자 매끈한 다양체(manifold). Modern Robotics 교재는 이 관점으로
꾸준히 진행되므로 단어에 익숙해지면 Phase 2부터 읽기가 훨씬 편해진다.

- Lie group / Lie algebra 개념
- `exp`/`log` map (축각 ↔ 회전행렬 변환의 정체)
- 트위스트(twist), 스크류(screw) 맛보기

---

## 🧪 실습 체크리스트

`notebooks/01_math_*.ipynb`로 다음을 직접 돌려본다.

- [ ] `rotation_x/y/z(theta)` 구현 → `robotics_lib.transforms` 승격
- [ ] 오일러각(ZYX) ↔ 회전행렬 양방향 변환
- [ ] 짐벌락 시각화 (두 축이 정렬될 때 자유도 손실)
- [ ] 쿼터니언 곱셈 구현 + `scipy.Rotation`과 일치 확인
- [ ] 동차변환 합성 체인(`T1 @ T2 @ T3`) 시각화 (ipywidgets 슬라이더)
- [ ] SLERP(구면 선형 보간)로 두 자세 사이 부드러운 보간

---

## 📖 참고 자료

### 🎥 영상 (가장 먼저 보면 좋음)
- **3Blue1Brown — Essence of Linear Algebra**: <https://www.3blue1brown.com/topics/linear-algebra>
  - 회전·기저·행렬곱의 기하학적 직관 회복
- **Visualizing Quaternions (Ben Eater × 3Blue1Brown)**: <https://eater.net/quaternions>
  - 인터랙티브하게 쿼터니언 이해

### 📚 교재
- **Kevin Lynch & Frank Park, _Modern Robotics: Mechanics, Planning, and Control_** (Cambridge)
  - 무료 PDF & 강의: <http://hades.mech.northwestern.edu/index.php/Modern_Robotics>
  - Coursera: <https://www.coursera.org/specializations/modernrobotics>
  - ⭐ **Chapter 3 (Rigid-Body Motions)** 이 Phase 1 전체에 해당
- **John J. Craig, _Introduction to Robotics: Mechanics and Control_ (4th ed.)**
  - Chapter 2 (Spatial Descriptions and Transformations)
- **Richard Murray, Zexiang Li, Shankar Sastry, _A Mathematical Introduction to Robotic Manipulation_** (무료)
  - <https://www.cds.caltech.edu/~murray/mlswiki/index.php/Main_Page>
- **Gilbert Strang, _Introduction to Linear Algebra_** — 선형대수 리프레시용

### 🧾 문서/논문
- James Diebel, *Representing Attitude: Euler Angles, Unit Quaternions, and Rotation Vectors* (Stanford, 2006)
  - <https://www.astro.rug.nl/software/kapteyn-beta/_downloads/attitude.pdf>
  - 회전 표현 모든 변환식이 한 PDF에 정리
- Wikipedia — [Rotation matrix](https://en.wikipedia.org/wiki/Rotation_matrix), [Quaternion](https://en.wikipedia.org/wiki/Quaternion), [Gimbal lock](https://en.wikipedia.org/wiki/Gimbal_lock)

### 🛠️ 라이브러리 문서
- `scipy.spatial.transform.Rotation`: <https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.transform.Rotation.html>
- `modern_robotics` Python 패키지: <https://github.com/NxRLab/ModernRobotics>

### 🇰🇷 한국어
- 표윤석, *ROS 로봇 프로그래밍* — 동차변환 부분
- 유튜브 **혁펜하임 / 다크프로그래머** 선형대수 강의

---

## 🔗 다음 단계

Phase 1에서 "프레임 간 변환"을 자유롭게 쓸 수 있게 되면 Phase 2 기구학(`docs/02-kinematics/`)에서
로봇 링크마다 붙은 프레임을 이어 붙이는 작업으로 자연스럽게 넘어간다.

## 노트
- (학습하면서 여기 추가)
