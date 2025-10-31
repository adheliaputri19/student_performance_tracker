from tracker.mahasiswa import Mahasiswa
from tracker.rekap_kelas import RekapKelas
import csv
import os

# Import dari tracker
try:
    from tracker import (
        load_attendance, compute_attendance_rate,
        load_grades, compute_final_grade,
        build_markdown_report, build_html_report, save_text
    )
    TRACKER_AVAILABLE = True
except ImportError:
    TRACKER_AVAILABLE = False

    try:
        from tracker.attendance import load_attendance, compute_attendance_rate
        from tracker.grades import load_grades, compute_final_grade
        from tracker.report import build_markdown_report, build_html_report, save_text
        TRACKER_AVAILABLE = True
    except ImportError:
        TRACKER_AVAILABLE = False


def load_csv(path):
    """Memuat data dari file CSV ke dalam list of dictionaries."""
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def bootstrap_from_csv(rekap, att_path, grd_path):
    """Menginisialisasi data rekap dari file CSV kehadiran dan nilai."""
    att = load_csv(att_path)
    grd = load_csv(grd_path)
    
    for row in att:
        m = Mahasiswa(row["student_id"], row["name"])
        rekap.tambah_mahasiswa(m)
        
        weeks = [k for k in row.keys() if k.startswith("week")]
        if weeks:
            total = len(weeks)
            hadir = 0
            for w in weeks:
                val = row[w].strip()
                if val != "":
                    hadir += int(val)
            rekap.set_hadir(m.nim, round(hadir/total*100.0, 2))
    
    by_nim = {}
    for g in grd:
        by_nim[g["student_id"]] = g
    
    for nim in list(rekap._by_nim.keys()):
        g = by_nim.get(nim)
        if g:
            rekap.set_penilaian(
                nim,
                quiz=float(g.get("quiz", 0) or 0),
                tugas=float(g.get("assignment", 0) or 0),
                uts=float(g.get("mid", 0) or 0),
                uas=float(g.get("final", 0) or 0),
            )


def tampilkan_rekap(rows):
    """Menampilkan rekap data mahasiswa dalam format tabel."""
    print("\nNIM | Nama | Hadir% | Akhir | Pred")
    print("--------------------------------------------")
    for r in rows:
        print("{:<10} | {:<6} | {:>6.2f} | {:>5.2f} | {}".format(
            r['nim'], r['nama'], r['hadir'], r['akhir'], r['predikat']
        ))
    print()


def filter_nilai_rendah(rows, batas=70):
    """Filter mahasiswa dengan nilai akhir di bawah batas tertentu."""
    return [r for r in rows if r['akhir'] < batas]


def orkestra_tracker():
    """Fungsi orkestra menggunakan tracker."""
    if not TRACKER_AVAILABLE:
        print("Error: tracker tidak tersedia!")
        return
    
    try:
        att = load_attendance("data/attendance.csv")
        grd = load_grades("data/grades.csv")
        
        idx_grades = {}
        for g in grd:
            idx_grades[g["student_id"]] = g
        
        combined = []
        for row in att:
            sid = row["student_id"]
            g = idx_grades.get(sid, {
                "quiz": 0, 
                "assignment": 0, 
                "mid": 0, 
                "final": 0, 
                "name": row["name"]
            })
            
            attendance_rate = compute_attendance_rate(row)
            final_score = compute_final_grade(g)
            
            combined.append({
                "student_id": sid,
                "name": row["name"],
                "attendance_rate": attendance_rate,
                "final_score": final_score,
            })
        
        print("\n=== HASIL STUDENT PERFORMANCE TRACKER ===")
        for r in combined:
            pred = "A" if r["final_score"] >= 85 else "B" if r["final_score"] >= 75 else "C" if r["final_score"] >= 65 else "D" if r["final_score"] >= 50 else "E"
            print(f"{r['student_id']} | {r['name']} | {r['attendance_rate']:.2f}% | {r['final_score']:.2f} | {pred}")
        
        output_dir = "out"
        output_file = "report.md"
        output_path = os.path.join(output_dir, output_file)
        
        os.makedirs(output_dir, exist_ok=True)
        
        md = build_markdown_report(combined)
        save_text(output_path, md)
        print(f"\n✅ Laporan tersimpan di {output_path} ({len(combined)} mahasiswa)")
        
    except Exception as e:
        print(f"Error dalam student performance tracker: {e}")


def simpan_laporan_html():
    """Menyimpan laporan dalam format HTML dengan warna berdasarkan predikat."""
    if not TRACKER_AVAILABLE:
        print("Error: tracker tidak tersedia!")
        return
    
    try:
        att = load_attendance("data/attendance.csv")
        grd = load_grades("data/grades.csv")
        
        idx_grades = {}
        for g in grd:
            idx_grades[g["student_id"]] = g
        
        combined = []
        for row in att:
            sid = row["student_id"]
            g = idx_grades.get(sid, {
                "quiz": 0, 
                "assignment": 0, 
                "mid": 0, 
                "final": 0, 
                "name": row["name"]
            })
            
            attendance_rate = compute_attendance_rate(row)
            final_score = compute_final_grade(g)
            
            combined.append({
                "student_id": sid,
                "name": row["name"],
                "attendance_rate": attendance_rate,
                "final_score": final_score,
            })
        
        output_dir = "out"
        output_file = "report.html"
        output_path = os.path.join(output_dir, output_file)
        
        os.makedirs(output_dir, exist_ok=True)
        
        html = build_html_report(combined)
        save_text(output_path, html)
        print(f"\n✅ Laporan HTML tersimpan di {output_path} ({len(combined)} mahasiswa)")
        print("💡 Buka file report.html di browser untuk melihat laporan dengan warna predikat")
        
    except Exception as e:
        print(f"Error dalam membuat laporan HTML: {e}")


def menu():
    """Fungsi menu utama aplikasi."""
    r = RekapKelas()
    
    while True:
        print("\n=== OOP Classroom ===")
        print("1) Muat dari CSV")
        print("2) Tambah mahasiswa")
        print("3) Ubah presensi")
        print("4) Ubah nilai")
        print("5) Lihat rekap")
        print("6) Filter nilai < 70")
        print("7) Simpan laporan Markdown")
        print("8) Simpan laporan HTML")
        print("9) Keluar")
        
        pilih = input("Pilih: ").strip()
        
        try:
            if pilih == "1":
                bootstrap_from_csv(r, "data/attendance.csv", "data/grades.csv")
                print("OK, data dimuat.")
            
            elif pilih == "2":
                nim = input("NIM: ").strip()
                nama = input("Nama: ").strip()
                m = Mahasiswa(nim, nama)
                r.tambah_mahasiswa(m)
                print("Mahasiswa ditambah.")
            
            elif pilih == "3":
                nim = input("NIM: ").strip()
                hadir = float(input("Hadir %: ").strip())
                r.set_hadir(nim, hadir)
                print("Hadir diset.")
            
            elif pilih == "4":
                nim = input("NIM: ").strip()
                q = float(input("Quiz: ").strip())
                t = float(input("Tugas: ").strip())
                u = float(input("UTS: ").strip())
                a = float(input("UAS: ").strip())
                r.set_penilaian(nim, quiz=q, tugas=t, uts=u, uas=a)
                print("Nilai diset.")
            
            elif pilih == "5":
                tampilkan_rekap(r.rekap())
            
            elif pilih == "6":
                data_rekap = r.rekap()
                nilai_rendah = filter_nilai_rendah(data_rekap, 70)
                
                if nilai_rendah:
                    print(f"\n=== MAHASISWA DENGAN NILAI < 70 ({len(nilai_rendah)} orang) ===")
                    tampilkan_rekap(nilai_rendah)
                    
                    total_mahasiswa = len(data_rekap)
                    persentase = (len(nilai_rendah) / total_mahasiswa) * 100
                    print(f"Statistik: {len(nilai_rendah)} dari {total_mahasiswa} mahasiswa ({persentase:.1f}%) memiliki nilai di bawah 70")
                else:
                    print("\n✅ Tidak ada mahasiswa dengan nilai di bawah 70")
            
            elif pilih == "7":
                orkestra_tracker()
            
            elif pilih == "8":
                simpan_laporan_html()
            
            elif pilih == "9":
                print("bye.")
                break
            
            else:
                print("Pilihan tidak dikenal.")
                
        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    menu()