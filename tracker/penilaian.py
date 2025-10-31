# Menyimpan komponen nilai + hitung akhir berbobot

class Penilaian:
    """
    Kelas untuk mengelola nilai mahasiswa.
    """
    def __init__(self, quiz=0, tugas=0, uts=0, uas=0):
        """
        Inisialisasi objek Penilaian.
        """
        self._quiz = 0.0
        self._tugas = 0.0
        self._uts = 0.0
        self._uas = 0.0
        self.quiz = quiz
        self.tugas = tugas
        self.uts = uts
        self.uas = uas

    def _validate(self, v):
        """
        Validasi nilai antara 0-100.
        """
        if v < 0 or v > 100:
            raise ValueError("nilai harus 0..100")
        return float(v)
    
    @property
    def quiz(self): return self._quiz
    """
    Mendapatkan nilai quiz.
    """
    @quiz.setter
    def quiz(self, v): self._quiz = self._validate(v)
    """
    Mengatur nilai quiz.
    """

    @property
    def tugas(self): return self._tugas
    """
    Mendapatkan nilai tugas.
    """

    @tugas.setter
    def tugas(self, v): self._tugas = self._validate(v)
    """
    Mengatur nilai tugas.
    """

    @property
    def uts(self): return self._uts
    """
    Mendapatkan nilai UTS.
    """
    @uts.setter
    def uts(self, v): self._uts = self._validate(v)
    """
    Mengatur nilai UTS.
    """

    @property
    def uas(self): return self._uas
    """
    Mendapatkan nilai UAS.
    """
    @uas.setter
    def uas(self, v): self._uas = self._validate(v)
    """
    Mengatur nilai UAS.
    """

    def nilai_akhir(self, w_quiz=0.15, w_tugas=0.25, w_uts=0.25, w_uas=0.35):
        """
        Menghitung nilai akhir dengan bobot:
        Quiz: 15%, Tugas: 25%, UTS: 25%, UAS: 35%
        """
        skor = (
            self.quiz * w_quiz +
            self.tugas * w_tugas +
            self.uts * w_uts +
            self.uas * w_uas 
        )
        return round(skor, 2)
    
    def __repr__(self):
        return "<Penilaian q={} t={} uts={} uas={}>".format(self.quiz, self.tugas, self.uts, self.uas)