# 미니 Redis

키와 값을 메모리에 저장하는 명령행 프로그램입니다.
이중 연결 리스트, 해시맵, 최소 힙을 `dict`, `set`, `collections`, `hash()` 없이 직접 만들었습니다.

## 🩺 사전평가 지적별 답

평가 항목 14개의 부족한 점·보완을 번호별로 답했습니다: [docs/평가보완.md](docs/평가보완.md)

## 📚 미션 답안

모든 답은 [docs/미션답안.md](docs/미션답안.md)에 모았습니다.

| 질문 | 링크 |
| --- | --- |
| ✅ 해시 함수는 어떻게 칸 번호를 만드나 | [답 보기](docs/미션답안.md#g1-해시-함수가-칸-번호를-만드는-과정) |
| ✏️ 왜 체이닝과 연결 리스트인가 | [답 보기](docs/미션답안.md#g2-체이닝과-버킷-안의-구조) |
| ▶️ 버킷을 넓혀도 값이 남는 이유 | [답 보기](docs/미션답안.md#g3-버킷을-넓히는-절차) |
| ✅ 삽입·삭제·이동이 O(1)인 이유 | [답 보기](docs/미션답안.md#g4-연결-리스트의-삽입삭제이동이-한-번에-끝나는-이유) |
| ✅ 명령어와 오류 응답 | [답 보기](docs/미션답안.md#g5-명령어와-잘못된-입력) |
| 📄 시간 복잡도 | [답 보기](docs/미션답안.md#c-연산별-시간-복잡도) |
| 📄 파일을 나눈 이유 | [답 보기](docs/미션답안.md#f-파일을-나눈-이유) |
| ▶️ 초기 버킷 수가 8인 이유 | [답 보기](docs/미션답안.md#i-초기-버킷-수-8) |
| 🔗 보너스 | [답 보기](docs/미션답안.md#b-보너스) |
| 🩺 사전평가 보완 | [답 보기](docs/미션답안.md#e-사전평가-보완) |

## 실행 방법

Python 3.10 이상이 필요합니다. 설치할 패키지는 없습니다.

```powershell
python main.py
```

`mini-redis>`가 나오면 명령을 입력합니다. `exit` 또는 `quit`으로 끝냅니다.

## 명령어

| 명령 | 하는 일 | 결과 |
| --- | --- | --- |
| `SET key value` | 저장 | `OK` |
| `GET key` | 조회 | `"value"` 또는 `(nil)` |
| `DEL key` | 삭제 | `(integer) 1` 또는 `(integer) 0` |
| `EXISTS key` | 있는지 확인 | `(integer) 1` 또는 `(integer) 0` |
| `DBSIZE` | 키 개수 | `(integer) N` |
| `KEYS` | 모든 키 | `1. "key"` … 또는 `(empty array)` |

명령어는 대소문자를 가리지 않습니다. 공백이 있는 값은 큰따옴표로 감쌉니다.

## 파일

| 파일 | 내용 | 가져다 쓰는 것 |
| --- | --- | --- |
| `main.py` | **진입점.** 한 줄을 읽어 나누고 명령을 실행 | `hash_map` |
| `hash_map.py` | 체이닝 해시맵 `HashMap`, 0.75 초과 시 2배 확장 | `linked_list` |
| `linked_list.py` | 이중 연결 리스트 `LinkedList` | 없음 |
| `min_heap.py` | 최소 힙 `MinHeap` (다음 미션의 만료 처리용) | 없음 |
| `check_*.py` | 동작 확인 스크립트 (`check_capacity.py`, `check_trace.py` 포함) | 위 파일 |
| [docs/run.md](docs/run.md) | 실행 화면 | |
| [docs/verification.md](docs/verification.md) | 자료구조 동작 확인 기록 | |

진입 흐름: `main()` → `split_words()` → `execute()` → `HashMap` → 출력

## 보너스 과제

동적 배열, 덱, 이진 트리, 이진 탐색 트리: [docs/bonus.md](docs/bonus.md) (`python bonus_demo.py`)

## 발표 자료

- 발표자료: [docs/발표자료.md](docs/발표자료.md)
- 시연 시나리오: [docs/시연시나리오.md](docs/시연시나리오.md)
