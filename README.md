# Image to PDF Converter

이미지 파일들을 하나의 PDF로 변환하는 파이썬 프로그램입니다.

## 기능

- `imgs` 폴더의 모든 이미지 파일을 스캔하여 단일 PDF로 변환
- 지원 형식: JPG, JPEG, PNG, GIF, BMP, TIFF
- 파일명은 `YYMMDD_FirstImageName.pdf` 형식으로 자동 생성
- 이미지는 파일명 알파벳 순서로 정렬되어 PDF에 포함됨

## 설치

```bash
pip install -r requirements.txt
```

또는

```bash
pip install Pillow
```

## 사용법

```bash
python convert_images_to_pdf.py
```

프로그램은 다음과 같이 동작합니다:
1. `imgs` 폴더에서 이미지 파일을 검색
2. 파일명 순서로 정렬
3. 하나의 PDF 파일로 변환
4. `result` 폴더에 저장 (폴더가 없으면 자동 생성)

## 폴더 구조

```
.
├── convert_images_to_pdf.py  # 메인 스크립트
├── imgs/                      # 입력 이미지 폴더
├── result/                    # 출력 PDF 폴더
├── requirements.txt           # 필요한 패키지 목록
└── README.md                  # 이 파일
```

## 예제

`imgs` 폴더에 다음 파일들이 있는 경우:
- image1.jpg
- image2.png
- photo.gif

2023년 10월 25일에 실행하면:
- `result/231025_image1.pdf` 파일 생성
- PDF는 image1.jpg, image2.png, photo.gif 순서로 페이지 포함

## 오류 처리

- 이미지 파일이 없으면 오류 메시지 출력 후 종료
- 손상된 이미지는 건너뛰고 나머지 이미지 처리
- 권한 문제 발생 시 적절한 오류 메시지 출력

## 요구사항

- Python 3.6 이상
- Pillow 라이브러리
