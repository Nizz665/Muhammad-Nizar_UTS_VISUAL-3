# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formJenisikan.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFormLayout, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_FormJenisikan(object):
    def setupUi(self, FormJenisikan):
        if not FormJenisikan.objectName():
            FormJenisikan.setObjectName(u"FormJenisikan")
        FormJenisikan.resize(330, 376)
        self.formLayoutWidget = QWidget(FormJenisikan)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(20, 20, 291, 71))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.iDJenisIkanLabel = QLabel(self.formLayoutWidget)
        self.iDJenisIkanLabel.setObjectName(u"iDJenisIkanLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.iDJenisIkanLabel)

        self.editjenis = QLineEdit(self.formLayoutWidget)
        self.editjenis.setObjectName(u"editjenis")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.editjenis)

        self.namaJenisIkanLabel = QLabel(self.formLayoutWidget)
        self.namaJenisIkanLabel.setObjectName(u"namaJenisIkanLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.namaJenisIkanLabel)

        self.editnamajenis = QLineEdit(self.formLayoutWidget)
        self.editnamajenis.setObjectName(u"editnamajenis")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.editnamajenis)

        self.btnSimpan = QPushButton(FormJenisikan)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(20, 100, 93, 29))
        self.btnUbah = QPushButton(FormJenisikan)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(20, 130, 93, 29))
        self.btnHapus = QPushButton(FormJenisikan)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(160, 100, 93, 29))
        self.tabelJenisikan = QTableWidget(FormJenisikan)
        if (self.tabelJenisikan.columnCount() < 2):
            self.tabelJenisikan.setColumnCount(2)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelJenisikan.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelJenisikan.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        self.tabelJenisikan.setObjectName(u"tabelJenisikan")
        self.tabelJenisikan.setGeometry(QRect(20, 170, 291, 181))

        self.retranslateUi(FormJenisikan)

        QMetaObject.connectSlotsByName(FormJenisikan)
    # setupUi

    def retranslateUi(self, FormJenisikan):
        FormJenisikan.setWindowTitle(QCoreApplication.translate("FormJenisikan", u"Form", None))
        self.iDJenisIkanLabel.setText(QCoreApplication.translate("FormJenisikan", u"ID Jenis Ikan", None))
        self.namaJenisIkanLabel.setText(QCoreApplication.translate("FormJenisikan", u"Nama Jenis Ikan", None))
        self.btnSimpan.setText(QCoreApplication.translate("FormJenisikan", u"Simpan", None))
        self.btnUbah.setText(QCoreApplication.translate("FormJenisikan", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("FormJenisikan", u"Hapus", None))
        ___qtablewidgetitem = self.tabelJenisikan.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("FormJenisikan", u"ID Jenis Ikan", None));
        ___qtablewidgetitem1 = self.tabelJenisikan.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("FormJenisikan", u"Nama Jenis Ikan", None));
    # retranslateUi

