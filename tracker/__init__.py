# tracker/__init__.py
"""
Student Performance Tracker Package

Fitur:
- Kelola data mahasiswa
- Hitung presensi dan nilai
- Generate laporan Markdown dan HTML
- Filter data mahasiswa
"""

__version__ = "1.0.0"
__author__ = "Teacher Assist"
__description__ = "Package untuk mengelola presensi dan nilai mahasiswa"

from .attendance import load_attendance, compute_attendance_rate
from .grades import load_grades, compute_final_grade
from .report import build_markdown_report, build_html_report, save_text, letter_grade

# Export semua fungsi yang tersedia
__all__ = [
    'load_attendance',
    'compute_attendance_rate', 
    'load_grades',
    'compute_final_grade',
    'build_markdown_report',
    'build_html_report',
    'save_text',
    'letter_grade'
]