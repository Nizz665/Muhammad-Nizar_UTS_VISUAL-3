# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QMainWindow, QMenu, QMenuBar,
    QSizePolicy, QStatusBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(292, 286)
        self.actionData_admin = QAction(MainWindow)
        self.actionData_admin.setObjectName(u"actionData_admin")
        self.actionData_Anggota = QAction(MainWindow)
        self.actionData_Anggota.setObjectName(u"actionData_Anggota")
        self.actionjenis_ikan = QAction(MainWindow)
        self.actionjenis_ikan.setObjectName(u"actionjenis_ikan")
        self.actionikan = QAction(MainWindow)
        self.actionikan.setObjectName(u"actionikan")
        self.actionalat_tangkap = QAction(MainWindow)
        self.actionalat_tangkap.setObjectName(u"actionalat_tangkap")
        self.actionkawasan_budidaya = QAction(MainWindow)
        self.actionkawasan_budidaya.setObjectName(u"actionkawasan_budidaya")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 292, 26))
        self.menuHalaman_Utama = QMenu(self.menubar)
        self.menuHalaman_Utama.setObjectName(u"menuHalaman_Utama")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuHalaman_Utama.menuAction())
        self.menuHalaman_Utama.addAction(self.actionjenis_ikan)
        self.menuHalaman_Utama.addAction(self.actionikan)
        self.menuHalaman_Utama.addAction(self.actionalat_tangkap)
        self.menuHalaman_Utama.addAction(self.actionkawasan_budidaya)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actionData_admin.setText(QCoreApplication.translate("MainWindow", u"Data admin", None))
        self.actionData_Anggota.setText(QCoreApplication.translate("MainWindow", u"Data Anggota", None))
        self.actionjenis_ikan.setText(QCoreApplication.translate("MainWindow", u"jenis ikan", None))
        self.actionikan.setText(QCoreApplication.translate("MainWindow", u"ikan", None))
        self.actionalat_tangkap.setText(QCoreApplication.translate("MainWindow", u"alat tangkap", None))
        self.actionkawasan_budidaya.setText(QCoreApplication.translate("MainWindow", u"kawasan budidaya", None))
        self.menuHalaman_Utama.setTitle(QCoreApplication.translate("MainWindow", u"Halaman Utama", None))
    # retranslateUi

