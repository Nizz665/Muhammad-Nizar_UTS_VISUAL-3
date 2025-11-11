# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formKawasanbudidaya.ui'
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
        Form.resize(553, 418)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(20, 20, 511, 131))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.iDKawasanLabel = QLabel(self.formLayoutWidget)
        self.iDKawasanLabel.setObjectName(u"iDKawasanLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.iDKawasanLabel)

        self.editidkawasan = QLineEdit(self.formLayoutWidget)
        self.editidkawasan.setObjectName(u"editidkawasan")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.editidkawasan)

        self.namaKawasanLabel = QLabel(self.formLayoutWidget)
        self.namaKawasanLabel.setObjectName(u"namaKawasanLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.namaKawasanLabel)

        self.editnamakawasan = QLineEdit(self.formLayoutWidget)
        self.editnamakawasan.setObjectName(u"editnamakawasan")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.editnamakawasan)

        self.luasKawasanLabel = QLabel(self.formLayoutWidget)
        self.luasKawasanLabel.setObjectName(u"luasKawasanLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.luasKawasanLabel)

        self.editluaskawasan = QLineEdit(self.formLayoutWidget)
        self.editluaskawasan.setObjectName(u"editluaskawasan")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.editluaskawasan)

        self.jenisKawasanLabel = QLabel(self.formLayoutWidget)
        self.jenisKawasanLabel.setObjectName(u"jenisKawasanLabel")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.jenisKawasanLabel)

        self.editjeniskawasan = QLineEdit(self.formLayoutWidget)
        self.editjeniskawasan.setObjectName(u"editjeniskawasan")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.editjeniskawasan)

        self.btnSimpan = QPushButton(Form)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(20, 160, 93, 29))
        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(240, 160, 93, 29))
        self.btnUbah = QPushButton(Form)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(130, 160, 93, 29))
        self.tabelKawasanbudidaya = QTableWidget(Form)
        if (self.tabelKawasanbudidaya.columnCount() < 4):
            self.tabelKawasanbudidaya.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelKawasanbudidaya.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelKawasanbudidaya.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabelKawasanbudidaya.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabelKawasanbudidaya.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.tabelKawasanbudidaya.setObjectName(u"tabelKawasanbudidaya")
        self.tabelKawasanbudidaya.setGeometry(QRect(20, 200, 511, 192))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.iDKawasanLabel.setText(QCoreApplication.translate("Form", u"ID Kawasan", None))
        self.namaKawasanLabel.setText(QCoreApplication.translate("Form", u"Nama Kawasan", None))
        self.luasKawasanLabel.setText(QCoreApplication.translate("Form", u"Luas Kawasan", None))
        self.jenisKawasanLabel.setText(QCoreApplication.translate("Form", u"Jenis Kawasan", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        ___qtablewidgetitem = self.tabelKawasanbudidaya.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"ID Kawasan", None));
        ___qtablewidgetitem1 = self.tabelKawasanbudidaya.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Nama Kawasan", None));
        ___qtablewidgetitem2 = self.tabelKawasanbudidaya.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Luas Kawasan", None));
        ___qtablewidgetitem3 = self.tabelKawasanbudidaya.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Jenis budidaya", None));
    # retranslateUi

