from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud_jenis

class JenisIkan(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        filenya = QFile('formJenisikan.ui')
        filenya.open(QFile.ReadOnly)

        muatfile = QUiLoader()
        self.formJenisikan = muatfile.load(filenya)
        self.formJenisikan.setParent(self)
        self.resize(self.formJenisikan.size())

        # Buat objek CRUD
        self.aksicrud = crud_jenis()

        # Hubungkan tombol ke fungsi
        self.formJenisikan.btnSimpan.clicked.connect(self.aksiSimpanjenis)
        self.formJenisikan.btnUbah.clicked.connect(self.aksiUbahjenis)
        self.formJenisikan.btnHapus.clicked.connect(self.aksiHapusjenis)

        # Tampilkan data awal
        self.tampilDataJenis()

        # Klik tabel → isi input otomatis
        self.formJenisikan.tabelJenisikan.cellClicked.connect(self.pilihBaris)

    # ================== SIMPAN ==================
    def aksiSimpanjenis(self):
        id_jenis = self.formJenisikan.editjenis.text()
        nama_jenis = self.formJenisikan.editnamajenis.text()

        if not id_jenis or not nama_jenis:
            QMessageBox.warning(self, "Peringatan", "ID Jenis dan Nama Jenis tidak boleh kosong!")
            return

        try:
            self.aksicrud.simpanJenisikan(id_jenis, nama_jenis)
            QMessageBox.information(self, "Sukses", "Data jenis ikan berhasil disimpan!")
            self.tampilDataJenis()
            self.clearInput()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menyimpan data!\n{e}")

    # ================== UBAH ==================
    def aksiUbahjenis(self):
        id_jenis = self.formJenisikan.editjenis.text()
        nama_jenis = self.formJenisikan.editnamajenis.text()

        if not id_jenis:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan diubah!")
            return

        try:
            self.aksicrud.ubahJenisikan(id_jenis, nama_jenis)
            QMessageBox.information(self, "Sukses", "Data jenis ikan berhasil diubah!")
            self.tampilDataJenis()
            self.clearInput()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal mengubah data!\n{e}")

    # ================== HAPUS ==================
    def aksiHapusjenis(self):
        id_jenis = self.formJenisikan.editjenis.text()

        if not id_jenis:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus!")
            return

        tanya = QMessageBox.question(
            self, "Konfirmasi", "Apakah Anda yakin ingin menghapus data ini?",
            QMessageBox.Yes | QMessageBox.No
        )

        if tanya == QMessageBox.Yes:
            try:
                self.aksicrud.hapusJenisikan(id_jenis)
                QMessageBox.information(self, "Sukses", "Data jenis ikan berhasil dihapus!")
                self.tampilDataJenis()
                self.clearInput()
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Gagal menghapus data!\n{e}")

    # ================== TAMPIL ==================
    def tampilDataJenis(self):
        data = self.aksicrud.tampilJenisikan()

        # Kosongkan tabel dulu
        self.formJenisikan.tabelJenisikan.setRowCount(0)

        # Isi data ke tabel
        for row_num, row_data in enumerate(data):
            self.formJenisikan.tabelJenisikan.insertRow(row_num)
            for col_num, col_data in enumerate(row_data):
                self.formJenisikan.tabelJenisikan.setItem(row_num, col_num, QTableWidgetItem(str(col_data)))

    # ================== PILIH BARIS ==================
    def pilihBaris(self, row):
        """Ambil data dari tabel saat diklik"""
        id_jenis = self.formJenisikan.tabelJenisikan.item(row, 0).text()
        nama_jenis = self.formJenisikan.tabelJenisikan.item(row, 1).text()

        self.formJenisikan.editjenis.setText(id_jenis)
        self.formJenisikan.editnamajenis.setText(nama_jenis)

    # ================== CLEAR INPUT ==================
    def clearInput(self):
        """Kosongkan semua input"""
        self.formJenisikan.editjenis.clear()
        self.formJenisikan.editnamajenis.clear()
