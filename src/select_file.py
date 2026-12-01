import sys
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"


def select_file():
    """List CSVs in data/, then pick one by number or file name (extension optional)."""
    files = sorted(DATA_DIR.glob("*.csv"))
    if not files:
        sys.exit(f"{DATA_DIR}에 CSV 파일이 없습니다.")

    print("data/ 파일 목록:")
    for i, f in enumerate(files, start=1):
        print(f"  {i}. {f.name}")

    choice = input("번호 또는 파일명: ").strip()

    if choice.isdigit() and 1 <= int(choice) <= len(files):
        return files[int(choice) - 1]
    for f in files:
        if choice in (f.name, f.stem):
            return f
    sys.exit(f"'{choice}'에 해당하는 파일이 없습니다.")
