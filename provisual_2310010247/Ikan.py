from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud_ikan
from crud import crud_jenis  # buat ambil data jenis ikan ke combobox

class Ikan(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        # === Load file UI ===
        file_ui = QFile("formIkan.ui")
        file_ui.open(QFile.ReadOnly)
        muat_ui = QUiLoader()
        self.formIkan = muat_ui.load(file_ui, self)
        file_ui.close()
        self.resize(self.formIkan.width(), self.formIkan.height())

        # === Buat objek CRUD ===
        self.aksiikan = crud_ikan()
        self.aksijenis = crud_jenis()

        # === Isi combobox dengan data jenis ikan ===
        self.isiComboJenis()

        # === Tampilkan data ke tabel ===
        self.tampilIkan()

        # === Hubungkan tombol dengan fungsi ===
        self.formIkan.btnSimpan.clicked.connect(self.simpanIkan)
        self.formIkan.btnUbah.clicked.connect(self.ubahIkan)
        self.formIkan.btnHapus.clicked.connect(self.hapusIkan)
        self.formIkan.tabelIkan.cellClicked.connect(self.pilihBaris)

    # -----------------------------------------------------
    def isiComboJenis(self):
        """Isi combobox dari tabel jenis_ikan"""
        self.formIkan.combojenisikan.clear()
        data = self.aksijenis.tampilJenisikan()
        for baris in data:
            id_jenis = baris[0]
            nama_jenis = baris[1]
            # tampilkan nama tapi simpan id-nya
            self.formIkan.combojenisikan.addItem(nama_jenis, id_jenis)

    # -----------------------------------------------------
    def tampilIkan(self):
        """Tampilkan data ikan ke tabel"""
        data = self.aksiikan.tampilIkan()
        self.formIkan.tabelIkan.setRowCount(len(data))
        self.formIkan.tabelIkan.setColumnCount(3)
        self.formIkan.tabelIkan.setHorizontalHeaderLabels(["ID Ikan", "Nama Ikan", "Jenis Ikan"])

        for row, isi in enumerate(data):
            for col, value in enumerate(isi):
                self.formIkan.tabelIkan.setItem(row, col, QTableWidgetItem(str(value)))

    # -----------------------------------------------------
    def simpanIkan(self):
        id_ikan = self.formIkan.editidikan.text()
        nama_ikan = self.formIkan.editnamaikan.text()
        id_jenisikan = self.formIkan.combojenisikan.currentData()

        if not id_ikan or not nama_ikan:
            QMessageBox.warning(self, "Peringatan", "Isi semua data terlebih dahulu!")
            return

        try:
            self.aksiikan.simpanIkan(id_ikan, id_jenisikan, nama_ikan)
            QMessageBox.information(self, "Sukses", "Data ikan berhasil disimpan!")
            self.tampilIkan()  # refresh otomatis
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menyimpan data!\n{e}")

    # -----------------------------------------------------
    def ubahIkan(self):
        id_ikan = self.formIkan.editidikan.text()
        nama_ikan = self.formIkan.editnamaikan.text()
        id_jenisikan = self.formIkan.combojenisikan.currentData()

        try:
            self.aksiikan.ubahIkan(id_ikan, id_jenisikan, nama_ikan)
            QMessageBox.information(self, "Sukses", "Data ikan berhasil diubah!")
            self.tampilIkan()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal mengubah data!\n{e}")

    # -----------------------------------------------------
    def hapusIkan(self):
        id_ikan = self.formIkan.editidikan.text()
        if not id_ikan:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus!")
            return

        tanya = QMessageBox.question(self, "Konfirmasi", "Yakin ingin menghapus data ini?")
        if tanya == QMessageBox.Yes:
            try:
                self.aksiikan.hapusIkan(id_ikan)
                QMessageBox.information(self, "Sukses", "Data ikan berhasil dihapus!")
                self.tampilIkan()
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Gagal menghapus data!\n{e}")

    # -----------------------------------------------------
    def pilihBaris(self, row):
        """Ambil data dari tabel ke input saat diklik"""
        id_ikan = self.formIkan.tabelIkan.item(row, 0).text()
        nama_ikan = self.formIkan.tabelIkan.item(row, 1).text()
        jenis_ikan = self.formIkan.tabelIkan.item(row, 2).text()

        self.formIkan.editidikan.setText(id_ikan)
        self.formIkan.editnamaikan.setText(nama_ikan)

        # pilih combobox sesuai nama jenis ikan
        index = self.formIkan.combojenisikan.findText(jenis_ikan)
        if index >= 0:
            self.formIkan.combojenisikan.setCurrentIndex(index)
