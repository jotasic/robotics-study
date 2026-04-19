# 🤖 Robotics Study

로봇공학 기초부터 ROS2 매니퓰레이터 제어까지의 학습 여정을 기록하는 레포입니다.

## 🎯 목표
- 로봇 기구학·동역학의 수학적 기초 체득
- ROS2 생태계 익히기
- 최종: 시뮬레이션에서 6-DOF 로봇 팔 Pick & Place 구현

## 📚 학습 로드맵

### Phase 1 — 수학 기초
- [ ] 선형대수 복습 (벡터, 행렬 연산)
- [ ] 회전행렬 / 오일러각 / 쿼터니언
- [ ] 동차변환 (Homogeneous Transformation)

### Phase 2 — 기구학
- [ ] DH 파라미터
- [ ] 정기구학 (Forward Kinematics)
- [ ] 역기구학 (Inverse Kinematics)
- [ ] 자코비안과 특이점

### Phase 3 — 동역학 & 제어
- [ ] 라그랑주 동역학
- [ ] PID 제어 / 서보 튜닝
- [ ] 궤적 계획 (Trajectory Planning)
- [ ] **실시간 제어 (Xenomai)** — Ubuntu 24.04 전용
  - [ ] 실시간 커널 개념 (PREEMPT_RT vs Xenomai co-kernel)
  - [ ] Xenomai 설치 및 실시간 태스크 작성
  - [ ] 제어 루프 지연(jitter) 측정

### Phase 4 — ROS2
- [ ] ROS2 Jazzy 환경 구축 (Ubuntu 24.04)
- [ ] 노드 / 토픽 / 서비스 / 액션
- [ ] TF2, URDF/Xacro
- [ ] MoveIt2, Gazebo 시뮬레이션
- [ ] (macOS 사용자) Docker 기반 ROS2 Jazzy 개발환경 구축

### Phase 5 — 행동 트리 (Behavior Trees)
- [ ] BT 기본 개념 (Control/Action/Condition 노드, Tick 구조)
- [ ] `py_trees` / `py_trees_ros`로 파이썬 BT 실습
- [ ] `BehaviorTree.CPP` + **Groot2**로 시각적 BT 설계
- [ ] Nav2의 BT 네비게이션 분석
- [ ] MoveIt2 Task Constructor와 BT 연동
- [ ] FSM 대비 BT의 장단점 정리

## 🛠️ 개발 환경

### 지원 OS
- **Ubuntu 24.04 LTS** — 풀 개발 환경 (ROS2 Jazzy 포함)
- **macOS** — 학습 파트(Python)만 지원. ROS2는 Docker로 우회.

### 공통 도구
- Python 3.12 (uv로 관리)
- Formatter: black (line-length=120), isort (black profile)

### 설치 (Ubuntu / macOS 공통)

```bash
# uv 설치 (최초 1회)
curl -LsSf https://astral.sh/uv/install.sh | sh

# 의존성 동기화 (개발 도구 포함)
uv sync --all-groups
```

### 포매팅

```bash
uv run black .
uv run isort .
```

### ROS2 (Ubuntu 24.04 전용)

Phase 4 진입 시 `ros2_ws/README.md`의 안내에 따라 ROS2 Jazzy를 설치.
macOS에서는 동일 환경의 Docker 이미지를 사용 예정.

## 📁 디렉터리 구조

- `docs/` — 이론 정리 (Phase별)
- `notebooks/` — Jupyter 실습
- `src/robotics_lib/` — 재사용 파이썬 모듈
- `ros2_ws/` — ROS2 워크스페이스
- `experiments/` — 빠른 실험 코드
- `projects/` — 단위 프로젝트

## 📖 참고 자료

- John J. Craig, *Introduction to Robotics: Mechanics and Control*
- Kevin Lynch, *Modern Robotics* (Coursera / Northwestern)
- ROS2 공식 문서: <https://docs.ros.org>
- 표윤석, *ROS 로봇 프로그래밍*

## 📝 커밋 규칙

`[P{phase}-{topic}] {message}` 형태 권장.

예:
- `[P1-math] Add rotation matrix notes`
- `[P2-kinematics] Implement FK for 2-link arm`
- `[P4-ros2] First publisher/subscriber example`
- `[docs] Update roadmap checklist`
