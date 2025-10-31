# Representasi Mahasiswa dengan enkapsulasi kehadiran.
class Mahasiswa:
    """
    Kelas untuk merepresentasikan data mahasiswa.
    """
    def __init__(self, nim, nama):
        """
        Inisialisasi objek Mahasiswa.
        """
        self.nim = nim
        self.nama = nama
        self._hadir_persen = 0.0 # protected (konvensi)
    
    @property
    def hadir_persen(self):
        """
        Mendapatkan persentase kehadiran.
        """
        return self._hadir_persen
 
    @hadir_persen.setter
    def hadir_persen(self, v):
        """
        Mengatur persentase kehadiran dengan validasi.
        """
        if v < 0 or v > 100:
            raise ValueError("hadir_persen harus 0..100")
        self._hadir_persen = float(v)

    def __repr__(self):
        """
        Menampilkan informasi profil singkat mahasiswa.
        """
        return "<Mahasiswa {} {} hadir={:.2f}%>".format(self.nim,
        self.nama, self.hadir_persen)
