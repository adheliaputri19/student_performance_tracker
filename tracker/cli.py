# tracker/cli.py
"""
Command Line Interface untuk tracker
"""

import argparse
import sys
import os

def run_from_csv():
    """Jalankan tracker langsung dari data CSV"""
    from tracker import (
        load_attendance, compute_attendance_rate,
        load_grades, compute_final_grade,
        build_markdown_report, build_html_report, save_text
    )
    
    try:
        # Load data
        att = load_attendance("data/attendance.csv")
        grd = load_grades("data/grades.csv")
        
        if not att or not grd:
            print("Error: Data tidak ditemukan!")
            return
        
        # Process data
        idx_grades = {}
        for g in grd:
            idx_grades[g["student_id"]] = g
        
        combined = []
        for row in att:
            sid = row["student_id"]
            g = idx_grades.get(sid, {
                "quiz": 0, "assignment": 0, "mid": 0, "final": 0, "name": row["name"]
            })
            
            attendance_rate = compute_attendance_rate(row)
            final_score = compute_final_grade(g)
            
            combined.append({
                "student_id": sid,
                "name": row["name"],
                "attendance_rate": attendance_rate,
                "final_score": final_score,
            })
        
        # Generate reports
        os.makedirs("out", exist_ok=True)
        
        # Markdown report
        md = build_markdown_report(combined)
        save_text("out/report.md", md)
        print(f"✅ Laporan Markdown: out/report.md ({len(combined)} mahasiswa)")
        
        # HTML report
        html = build_html_report(combined)
        save_text("out/report.html", html)
        print(f"✅ Laporan HTML: out/report.html")
        
        # Display summary
        print(f"\n📊 SUMMARY:")
        print(f"Total mahasiswa: {len(combined)}")
        
        # Hitung statistik predikat
        predikat_count = {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0}
        for r in combined:
            pred = "A" if r["final_score"] >= 85 else "B" if r["final_score"] >= 75 else "C" if r["final_score"] >= 65 else "D" if r["final_score"] >= 50 else "E"
            predikat_count[pred] += 1
        
        for pred, count in predikat_count.items():
            if count > 0:
                print(f"Predikat {pred}: {count} mahasiswa")
        
    except Exception as e:
        print(f"Error: {e}")

def main():
    """Main CLI function"""
    parser = argparse.ArgumentParser(description="Student Performance Tracker")
    parser.add_argument("--csv", action="store_true", help="Jalankan langsung dari CSV files")
    parser.add_argument("--version", action="store_true", help="Tampilkan versi")
    
    args = parser.parse_args()
    
    if args.version:
        from . import __version__
        print(f"Student Performance Tracker v{__version__}")
        return
    
    if args.csv:
        run_from_csv()
    else:
        # Default: jalankan menu interaktif
        from app import menu
        menu()

if __name__ == "__main__":
    main()