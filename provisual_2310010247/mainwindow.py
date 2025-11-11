# This Python file uses the following encoding: utf-8
import sys

from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from JenisIkan import JenisIkan
from Ikan import Ikan
from AlatTangkap import AlatTangkap
from KawasanBudidaya import KawasanBudidaya

class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        filenya = QFile('form.ui')
        filenya.open(QFile.ReadOnly)

        muatfile = QUiLoader()
        self.formMenu=muatfile.load(filenya)
        self.resize(self.formMenu.size())
        self.setMenuBar(self.formMenu.menuBar())
        self.formMenu.actionjenis_ikan.triggered.connect(self.bukaformJenisikan)
        self.formMenu.actionikan.triggered.connect(self.bukaformIkan)
        self.formMenu.actionalat_tangkap.triggered.connect(self.bukaformAlatTangkap)
        self.formMenu.actionkawasan_budidaya.triggered.connect(self.bukaformKawasanBudidaya)

    def bukaformJenisikan(self):
        self.tampil = JenisIkan()
        self.tampil.show()

    def bukaformIkan(self):
        self.tampil = Ikan()
        self.tampil.show()

    def bukaformAlatTangkap(self):
        self.tampil = AlatTangkap()
        self.tampil.show()

    def bukaformKawasanBudidaya(self):
        self.tampil = KawasanBudidaya()
        self.tampil.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = MainWindow()
    widget.show()
    sys.exit(app.exec())
