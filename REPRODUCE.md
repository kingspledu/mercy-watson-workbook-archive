# 워크북 재현 안내

현재 프로젝트에서 python workbook-pages/build_catalog.py를 실행하면 모음 폴더를 다시 읽어 오프라인 카탈로그와 SHA-256 매니페스트를 만든다. 그 후 workbook-pages/index.html을 연다.

파일 재현은 장별 chapter.json, 확정 템플릿, 원본 생성 이미지, 장별 빌드 스크립트에 의존한다. 이미지 생성 결과의 동일 픽셀을 재현하려면 보존한 원본 이미지를 다시 사용한다. 6권의 경우 프로젝트 루트에서 python build_b06chNN_final.py로 컬러판을, python tmp/final_b06_bw.py 장번호로 흑백판을 조립한다. Python 환경에는 PyMuPDF, Pillow, NumPy, SciPy, ReportLab, python-pptx와 Windows 글꼴이 필요하다.

현재 목록에는 최종 모음 폴더의 실제 파일을 포함한다. 3권 12·13·16장 흑백판과 1권 1장 컬러 InDesign ZIP은 모음에 없다.

GitHub Release의 ZIP을 같은 모음 폴더에 풀면 파일 종류별 구조가 복원된다. manifest.json의 file, bytes, sha256 필드로 파일을 대조한다. 카탈로그를 재생성하려면 이 저장소를 workbook-pages 폴더에 두고, 옆의 output/Mercy-Watson-Workbooks-Books-01-06에 복원한 파일을 둔다. build_catalog.py를 실행한 뒤 package_release.py를 실행하면 권별 ZIP이 만들어진다.
