# 밑바닥부터 시작하는 딥러닝

사이토 고키의 『밑바닥부터 시작하는 딥러닝』 학습을 위한 저장소입니다.

## 실행 환경 (Anaconda + VS Code)

시스템의 Anaconda `base` 환경(Python 3.12.8)을 사용합니다.

- **`.ipynb` (Jupyter Notebook)**: VS Code에서 노트북을 연 뒤 우측 상단 **커널 선택(Select Kernel)**에서 Anaconda `base` 환경을 선택하세요.
- **`.py` 스크립트**: VS Code 우측 하단 Python 인터프리터를 `base`로 선택하거나, 터미널에서 `python`으로 실행하세요.

`ch0X/` 폴더 안에서 `common/` 또는 `dataset/` 모듈을 불러올 때는 파일 상단에 아래 코드를 추가할 수 있습니다:

```python
import os
import sys

sys.path.append(os.pardir)
```

## 폴더 구조

```text
.
├── ch01/       # 1장: 헬로 파이썬
├── ch02/       # 2장: 퍼셉트론
├── ch03/       # 3장: 신경망
├── ch04/       # 4장: 신경망 학습
├── ch05/       # 5장: 오차역전파법
├── ch06/       # 6장: 학습 관련 기술들
├── ch07/       # 7장: 합성곱 신경망(CNN)
├── ch08/       # 8장: 딥러닝
├── common/     # 공용 모듈 (활성화 함수, 계층, 옵티마이저 등)
├── dataset/    # 데이터셋 (MNIST 등)
├── requirements.txt
└── README.md
```
