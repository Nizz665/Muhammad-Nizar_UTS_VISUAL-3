from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud_alattangkap


class AlatTangkap(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        file = QFile('formAlatTangkap.ui')
        file.open(QFile.ReadOnly)
        muat = QUiLoader()
        self.formAlatTangkap = muat.load(file)
        self.formAlatTangkap.setParent(self)
        self.resize(self.formAlatTangkap.size())

        self.aksicrud = crud_alattangkap()

        # Tombol
        self.formAlatTangkap.btnSimpan.clicked.connect(self.aksiSimpan)
        self.formAlatTangkap.btnUbah.clicked.connect(self.aksiUbah)
        self.formAlatTangkap.btnHapus.clicked.connect(self.aksiHapus)

        # Klik tabel
        self.formAlatTangkap.tabelAlatTangkap.cellClicked.connect(self.isiFormDariTabel)

        self.tampilData()

    # Simpan data
    def aksiSimpan(self):
        id_alat = self.formAlatTangkap.editidalat.text()
        nama_alat = self.formAlatTangkap.editnamaalat.text()
        jumlah = self.formAlatTangkap.editjumlah.text()

        if not id_alat or not nama_alat or not jumlah:
            QMessageBox.warning(self, "Peringatan", "Semua kolom harus diisi!")
            return

        self.aksicrud.simpanAlatTangkap(id_alat, nama_alat, jumlah)
        QMessageBox.information(self, "Sukses", "Data berhasil disimpan!")
        self.tampilData()
        self.kosongkanInput()

    # Ubah data
    def aksiUbah(self):
        id_alat = self.formAlatTangkap.editidalat.text()
        nama_alat = self.formAlatTangkap.editnamaalat.text()
        jumlah = self.formAlatTangkap.editjumlah.text()

        if not id_alat:
            QMessageBox.warning(self, "Peringatan", "Masukkan ID alat tangkap yang ingin diubah!")
            return

        self.aksicrud.ubahAlatTangkap(id_alat, nama_alat, jumlah)
        QMessageBox.information(self, "Sukses", "Data berhasil diubah!")
        self.tampilData()
        self.kosongkanInput()

    # Hapus data
    def aksiHapus(self):
        id_alat = self.formAlatTangkap.editidalat.text()
        if not id_alat:
            QMessageBox.warning(self, "Peringatan", "Masukkan ID alat tangkap yang ingin dihapus!")
            return

        konfirmasi = QMessageBox.question(
            self,
            "Konfirmasi Hapus",
            f"Yakin ingin menghapus data dengan ID {id_alat}?",
            QMessageBox.Yes | QMessageBox.No
        )
        if konfirmasi == QMessageBox.Yes:
            self.aksicrud.hapusAlatTangkap(id_alat)
            QMessageBox.information(self, "Sukses", "Data berhasil dihapus!")
            self.tampilData()
            self.kosongkanInput()

    # Tampilkan data ke tabel
    def tampilData(self):
        data = self.aksicrud.tampilAlatTangkap()
        tabel = self.formAlatTangkap.tabelAlatTangkap
        tabel.setRowCount(0)
        for r, row in enumerate(data):
            tabel.insertRow(r)
            for c, col in enumerate(row):
                tabel.setItem(r, c, QTableWidgetItem(str(col)))
        tabel.resizeColumnsToContents()

    # Kosongkan input
    def kosongkanInput(self):
        self.formAlatTangkap.editidalat.clear()
        self.formAlatTangkap.editnamaalat.clear()
        self.formAlatTangkap.editjumlah.clear()

    # Isi otomatis form dari tabel
    def isiFormDariTabel(self, row, column):
        tabel = self.formAlatTangkap.tabelAlatTangkap
        self.formAlatTangkap.editidalat.setText(tabel.item(row, 0).text())
        self.formAlatTangkap.editnamaalat.setText(tabel.item(row, 1).text())
        self.formAlatTangkap.editjumlah.setText(tabel.item(row, 2).text())
