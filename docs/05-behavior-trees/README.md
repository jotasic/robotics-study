# Phase 5 — 행동 트리 (Behavior Trees)

로봇의 작업 수준(task-level) 의사결정을 다루는 행동 트리를 학습합니다.

## 왜 행동 트리인가
FSM(상태 머신)은 상태가 늘어날수록 전이(transition)가 기하급수적으로 복잡해짐.
행동 트리는 **모듈성·재사용성·가독성**이 뛰어나 게임 AI에서 시작되어
현대 로봇공학(특히 Nav2, MoveIt2 Task Constructor)의 표준 작업 계획 방식이 됨.

## 핵심 개념
- **Tick**: 트리를 루트부터 주기적으로 순회하는 실행 모델
- **노드 종류**
  - Control: Sequence, Fallback(Selector), Parallel
  - Decorator: Inverter, Retry, Timeout 등
  - Leaf: Action (실제 동작), Condition (조건 검사)
- **상태 반환**: SUCCESS / FAILURE / RUNNING

## 학습 목표
- [ ] BT 개념과 노드 종류 정리
- [ ] `py_trees`로 순수 파이썬 BT 실습 (OS 공용)
- [ ] `py_trees_ros`로 ROS2 통합 (Ubuntu)
- [ ] `BehaviorTree.CPP` + **Groot2**로 GUI 기반 BT 설계
- [ ] Nav2 기본 BT xml 분석
- [ ] 간단한 Pick & Place 시나리오를 BT로 구성

## 도구
- [py_trees](https://py-trees.readthedocs.io/) — Python BT (OS 공용)
- [BehaviorTree.CPP](https://www.behaviortree.dev/) — C++ BT (ROS2 표준)
- [Groot2](https://www.behaviortree.dev/groot) — BT 시각 편집기
