# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formAlatTangkap.ui'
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

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(400, 394)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(20, 10, 351, 101))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.iDAlatTangkapLabel = QLabel(self.formLayoutWidget)
        self.iDAlatTangkapLabel.setObjectName(u"iDAlatTangkapLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.iDAlatTangkapLabel)

        self.editidalat = QLineEdit(self.formLayoutWidget)
        self.editidalat.setObjectName(u"editidalat")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.editidalat)

        self.namaAlatTangkapLabel = QLabel(self.formLayoutWidget)
        self.namaAlatTangkapLabel.setObjectName(u"namaAlatTangkapLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.namaAlatTangkapLabel)

        self.editnamaalat = QLineEdit(self.formLayoutWidget)
        self.editnamaalat.setObjectName(u"editnamaalat")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.editnamaalat)

        self.jumlahLabel = QLabel(self.formLayoutWidget)
        self.jumlahLabel.setObjectName(u"jumlahLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.jumlahLabel)

        self.editjumlah = QLineEdit(self.formLayoutWidget)
        self.editjumlah.setObjectName(u"editjumlah")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.editjumlah)

        self.btnSimpan = QPushButton(Form)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(20, 120, 93, 29))
        self.btnUbah = QPushButton(Form)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(20, 150, 93, 29))
        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(150, 120, 93, 29))
        self.tabelAlatTangkap = QTableWidget(Form)
        if (self.tabelAlatTangkap.columnCount() < 2):
            self.tabelAlatTangkap.setColumnCount(2)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelAlatTangkap.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelAlatTangkap.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        self.tabelAlatTangkap.setObjectName(u"tabelAlatTangkap")
        self.tabelAlatTangkap.setGeometry(QRect(20, 190, 351, 192))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.iDAlatTangkapLabel.setText(QCoreApplication.translate("Form", u"ID Alat Tangkap", None))
        self.namaAlatTangkapLabel.setText(QCoreApplication.translate("Form", u"Nama Alat Tangkap", None))
        self.jumlahLabel.setText(QCoreApplication.translate("Form", u"Jumlah", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        ___qtablewidgetitem = self.tabelAlatTangkap.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"Nama Alat Tangkap", None));
        ___qtablewidgetitem1 = self.tabelAlatTangkap.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Jumlah", None));
    # retranslateUi

