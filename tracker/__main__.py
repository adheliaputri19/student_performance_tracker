# tracker/__main__.py (versi lengkap)
"""
Student Performance Tracker - Package Main Entry Point

Usage:
  python -m tracker                    # Menu interaktif
  python -m tracker --csv             # Jalankan langsung dari CSV
  python -m tracker --version         # Tampilkan versi
"""

import sys
import os

# Tambahkan parent directory ke path
parent_dir = os.path.dirname(os.path.dirname(__file__))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

def main():
    try:
        from tracker.cli import main as cli_main
        cli_main()
    except ImportError as e:
        print(f"Error: Tidak dapat menjalankan tracker - {e}")
        print("Pastikan semua dependencies terinstall dengan benar.")
        sys.exit(1)

if __name__ == "__main__":
    main()