# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_scene.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QFrame, QLabel,
    QLineEdit, QListWidget, QListWidgetItem, QMainWindow,
    QMenuBar, QPushButton, QSizePolicy, QStackedWidget,
    QStatusBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 650)
        MainWindow.setStyleSheet(u"QMainWindow {\n"
"    background-color: #FFFFFF;\n"
"    border: 3px solid #2B2B2B;\n"
"}")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setStyleSheet(u"background-color: #FFFFFF;")
        self.stackedWidget = QStackedWidget(self.centralwidget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.stackedWidget.setGeometry(QRect(0, 0, 800, 631))
        self.stackedWidget.setStyleSheet(u"QPushButton {\n"
"    background-color: white;\n"
"    border: 2px solid #CFCFCF;\n"
"    border-radius: 8px;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    padding-top: 2px;\n"
"    padding-left: 2px;\n"
"}")
        self.page = QWidget()
        self.page.setObjectName(u"page")
        self.page.setStyleSheet(u"background-color: #FFFFFF;")
        self.headerWidget = QWidget(self.page)
        self.headerWidget.setObjectName(u"headerWidget")
        self.headerWidget.setGeometry(QRect(0, 0, 800, 110))
        self.headerWidget.setStyleSheet(u"QWidget#headerWidget {\n"
"    background-color: #93B7A2;\n"
"    border: none;\n"
"}")
        self.titleLabel = QLabel(self.headerWidget)
        self.titleLabel.setObjectName(u"titleLabel")
        self.titleLabel.setGeometry(QRect(0, 0, 800, 110))
        self.titleLabel.setStyleSheet(u"QLabel {\n"
"    color: #1A1A1A;\n"
"    font-size: 48px;\n"
"    font-weight: 900;\n"
"    font-family: \"Arial\";\n"
"    background: transparent;\n"
"}")
        self.titleLabel.setAlignment(Qt.AlignCenter)
        self.searchBar = QLineEdit(self.page)
        self.searchBar.setObjectName(u"searchBar")
        self.searchBar.setGeometry(QRect(60, 132, 550, 42))
        self.searchBar.setStyleSheet(u"QLineEdit {\n"
"    background-color: #DCDCDC;\n"
"    color: #1E1E1E;\n"
"    padding: 8px 14px;\n"
"    font-size: 16px;\n"
"    border: 2px solid #2B2B2B;\n"
"    border-radius: 20px;\n"
"    font-family: \"Arial\";\n"
"}")
        self.pushButton = QPushButton(self.page)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setGeometry(QRect(630, 132, 110, 42))
        self.pushButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.pushButton.setStyleSheet(u"QPushButton {\n"
"    background-color: #C7E3C9;\n"
"    color: #1E1E1E;\n"
"    font-size: 15px;\n"
"    font-weight: bold;\n"
"    border: 2px solid #2B2B2B;\n"
"    border-radius: 20px;\n"
"    font-family: \"Arial\";\n"
"}\n"
"QPushButton:pressed {\n"
"    padding-top: 2px;\n"
"    padding-left: 2px;\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: #B4D9B7;\n"
"}")
        self.pushButton.setFlat(False)
        self.listWidget = QListWidget(self.page)
        self.listWidget.setObjectName(u"listWidget")
        self.listWidget.setGeometry(QRect(20, 190, 711, 421))
        self.listWidget.setStyleSheet(u"QListWidget {\n"
"    background-color: transparent;\n"
"    border: none;\n"
"    outline: none;\n"
"}\n"
"QListWidget::item {\n"
"    border: none;\n"
"    background: transparent;\n"
"}\n"
"QListWidget::item:selected {\n"
"    background: transparent;\n"
"}")
        self.listWidget.setFrameShape(QFrame.NoFrame)
        self.listWidget.setVerticalScrollMode(QAbstractItemView.ScrollPerPixel)
        self.listWidget.setSpacing(16)
        self.stackedWidget.addWidget(self.page)
        self.page_2 = QWidget()
        self.page_2.setObjectName(u"page_2")
        self.stackedWidget.addWidget(self.page_2)
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 18))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.stackedWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.titleLabel.setText(QCoreApplication.translate("MainWindow", u"Vocabulary", None))
        self.searchBar.setText("")
        self.searchBar.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\U0001f50d  Search...", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"Add Word", None))
    # retranslateUi

