from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud_kawasan

class KawasanBudidaya(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        file = QFile("formKawasanbudidaya.ui")
        file.open(QFile.ReadOnly)

        loader = QUiLoader()
        self.formKawasan = loader.load(file)
        self.formKawasan.setParent(self)
        self.resize(self.formKawasan.size())

        self.aksi = crud_kawasan()

        # Tombol CRUD
        self.formKawasan.btnSimpan.clicked.connect(self.simpan)
        self.formKawasan.btnUbah.clicked.connect(self.ubah)
        self.formKawasan.btnHapus.clicked.connect(self.hapus)
        self.formKawasan.tabelKawasanbudidaya.cellClicked.connect(self.isiForm)

        self.tampilData()

    # --- Tampilkan data ke tabel ---
    def tampilData(self):
        data = self.aksi.tampilKawasan()
        tbl = self.formKawasan.tabelKawasanbudidaya
        tbl.setRowCount(0)
        for r, row in enumerate(data):
            tbl.insertRow(r)
            for c, val in enumerate(row):
                tbl.setItem(r, c, QTableWidgetItem(str(val)))

    # --- Isi otomatis form dari tabel ---
    def isiForm(self, row, col):
        tbl = self.formKawasan.tabelKawasanbudidaya
        self.formKawasan.editidkawasan.setText(tbl.item(row, 0).text())
        self.formKawasan.editnamakawasan.setText(tbl.item(row, 1).text())
        self.formKawasan.editluaskawasan.setText(tbl.item(row, 2).text())
        self.formKawasan.editjeniskawasan.setText(tbl.item(row, 3).text())

    # --- Simpan data ---
    def simpan(self):
        idk = self.formKawasan.editidkawasan.text()
        nama = self.formKawasan.editnamakawasan.text()
        luas = self.formKawasan.editluaskawasan.text()
        jenis = self.formKawasan.editjeniskawasan.text()

        if QMessageBox.question(self, "Konfirmasi", "Simpan data ini?",
                                QMessageBox.Yes | QMessageBox.No) == QMessageBox.Yes:
            self.aksi.simpanKawasan(idk, nama, luas, jenis)
            self.tampilData()
            self.kosongkan()

    # --- Ubah data ---
    def ubah(self):
        idk = self.formKawasan.editidkawasan.text()
        nama = self.formKawasan.editnamakawasan.text()
        luas = self.formKawasan.editluaskawasan.text()
        jenis = self.formKawasan.editjeniskawasan.text()

        if QMessageBox.question(self, "Konfirmasi", "Ubah data ini?",
                                QMessageBox.Yes | QMessageBox.No) == QMessageBox.Yes:
            self.aksi.ubahKawasan(idk, nama, luas, jenis)
            self.tampilData()
            self.kosongkan()

    # --- Hapus data ---
    def hapus(self):
        idk = self.formKawasan.editidkawasan.text()
        if QMessageBox.question(self, "Konfirmasi", "Hapus data ini?",
                                QMessageBox.Yes | QMessageBox.No) == QMessageBox.Yes:
            self.aksi.hapusKawasan(idk)
            self.tampilData()
            self.kosongkan()

    # --- Kosongkan input ---
    def kosongkan(self):
        self.formKawasan.editidkawasan.clear()
        self.formKawasan.editnamakawasan.clear()
        self.formKawasan.editluaskawasan.clear()
        self.formKawasan.editjeniskawasan.clear()
