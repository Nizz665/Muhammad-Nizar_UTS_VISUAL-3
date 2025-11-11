# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formIkan.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFormLayout, QHeaderView,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QTableWidget, QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(400, 413)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(20, 20, 351, 94))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.iDIkanLabel = QLabel(self.formLayoutWidget)
        self.iDIkanLabel.setObjectName(u"iDIkanLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.iDIkanLabel)

        self.editidikan = QLineEdit(self.formLayoutWidget)
        self.editidikan.setObjectName(u"editidikan")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.editidikan)

        self.iDJenisIkanLabel = QLabel(self.formLayoutWidget)
        self.iDJenisIkanLabel.setObjectName(u"iDJenisIkanLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.iDJenisIkanLabel)

        self.combojenisikan = QComboBox(self.formLayoutWidget)
        self.combojenisikan.setObjectName(u"combojenisikan")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.combojenisikan)

        self.namaIkanLabel = QLabel(self.formLayoutWidget)
        self.namaIkanLabel.setObjectName(u"namaIkanLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.namaIkanLabel)

        self.editnamaikan = QLineEdit(self.formLayoutWidget)
        self.editnamaikan.setObjectName(u"editnamaikan")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.editnamaikan)

        self.btnSimpan = QPushButton(Form)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(20, 130, 93, 29))
        self.btnUbah = QPushButton(Form)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(20, 160, 93, 29))
        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(140, 130, 93, 29))
        self.tabelIkan = QTableWidget(Form)
        self.tabelIkan.setObjectName(u"tabelIkan")
        self.tabelIkan.setGeometry(QRect(20, 210, 351, 192))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.iDIkanLabel.setText(QCoreApplication.translate("Form", u"ID Ikan", None))
        self.iDJenisIkanLabel.setText(QCoreApplication.translate("Form", u"ID Jenis Ikan", None))
        self.namaIkanLabel.setText(QCoreApplication.translate("Form", u"Nama Ikan", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
    # retranslateUi

