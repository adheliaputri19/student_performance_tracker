from tracker.penilaian import Penilaian

class RekapKelas:
    """Kelas untuk mengelola rekap data kelas."""
    
    def __init__(self):
        """Inisialisasi rekap kelas."""
        self._by_nim = {}  # nim -> dict{'mhs': Mahasiswa, 'nilai': Penilaian}
    
    def tambah_mahasiswa(self, mhs):
        """Tambah mahasiswa ke rekap."""
        self._by_nim[mhs.nim] = {'mhs': mhs, 'nilai': Penilaian()}

    def set_hadir(self, nim, persen):
        """Set persentase kehadiran mahasiswa."""
        item = self._by_nim.get(nim)
        if not item:
            raise KeyError("NIM tidak ditemukan")
        item['mhs'].hadir_persen = persen
    
    def set_penilaian(self, nim, quiz=None, tugas=None, uts=None, uas=None):
        """Set nilai mahasiswa."""
        item = self._by_nim.get(nim)
        if not item:
            raise KeyError("NIM tidak ditemukan")
        p = item['nilai']
        if quiz is not None: p.quiz = quiz
        if tugas is not None: p.tugas = tugas
        if uts is not None: p.uts = uts
        if uas is not None: p.uas = uas

    def predikat(self, skor):
        """Tentukan predikat berdasarkan skor."""
        if skor >= 85: return "A"
        if skor >= 75: return "B"
        if skor >= 65: return "C"
        if skor >= 50: return "D"
        return "E"
    
    def rekap(self):
        """Hasilkan rekap data semua mahasiswa."""
        rows = []
        for nim, d in self._by_nim.items():
            m = d['mhs']
            p = d['nilai']
            akhir = p.nilai_akhir()
            rows.append({
                'nim': nim,
                'nama': m.nama,
                'hadir': m.hadir_persen,
                'akhir': akhir,
                'predikat': self.predikat(akhir),
            })
        return rows
    
    def rekap_rendah(self):
        """Filter mahasiswa dengan nilai akhir < 70."""
        semua = self.rekap()
        return [m for m in semua if m['akhir'] < 70]