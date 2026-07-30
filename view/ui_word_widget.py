# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'word_widget.ui'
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
from PySide6.QtWidgets import (QApplication, QGroupBox, QLabel, QPushButton,
    QSizePolicy, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(642, 102)
        self.groupBox = QGroupBox(Form)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setGeometry(QRect(0, 0, 641, 101))
        self.groupBox.setAutoFillBackground(False)
        self.groupBox.setStyleSheet(u"QGroupBox {\n"
"    background-color: #DCDCDC;\n"
"    border: 2px solid #2B2B2B;\n"
"    border-radius: 16px;\n"
"}")
        self.word = QLabel(self.groupBox)
        self.word.setObjectName(u"word")
        self.word.setGeometry(QRect(18, 10, 300, 28))
        self.word.setMinimumSize(QSize(0, 0))
        self.word.setStyleSheet(u"QLabel {\n"
"    font-size: 20px;\n"
"    font-weight: bold;\n"
"    color: #1E1E1E;\n"
"    font-family: \"Arial\";\n"
"    background: transparent;\n"
"    border: none;\n"
"}")
        self.word.setLineWidth(4)
        self.word.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignVCenter)
        self.word.setMargin(0)
        self.word.setIndent(-1)
        self.word_2 = QLabel(self.groupBox)
        self.word_2.setObjectName(u"word_2")
        self.word_2.setGeometry(QRect(10, 50, 624, 42))
        self.word_2.setStyleSheet(u"QLabel {\n"
"    background-color: #C7E3C9;\n"
"    color: #1E1E1E;\n"
"    padding: 8px;\n"
"    font-size: 14px;\n"
"    font-weight: bold;\n"
"    border: 1px solid #2B2B2B;\n"
"    border-radius: 18px;\n"
"    font-family: \"Arial\";\n"
"}")
        self.word_2.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignVCenter)
        self.deleteWord = QPushButton(self.groupBox)
        self.deleteWord.setObjectName(u"deleteWord")
        self.deleteWord.setGeometry(QRect(470, 10, 76, 30))
        self.deleteWord.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.deleteWord.setStyleSheet(u"QPushButton {\n"
"    background-color: #E8B4B8;\n"
"    color: #1E1E1E;\n"
"    font-size: 13px;\n"
"    font-weight: bold;\n"
"    border: 1px solid #2B2B2B;\n"
"    border-radius: 15px;\n"
"    font-family: \"Arial\";\n"
"}\n"
"QPushButton:pressed {\n"
"    padding-top: 2px;\n"
"    padding-left: 2px;\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: #DE9CA1;\n"
"}")
        self.editWord = QPushButton(self.groupBox)
        self.editWord.setObjectName(u"editWord")
        self.editWord.setGeometry(QRect(550, 10, 76, 30))
        self.editWord.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.editWord.setStyleSheet(u"QPushButton {\n"
"    background-color: #EDE7AE;\n"
"    color: #1E1E1E;\n"
"    font-size: 13px;\n"
"    font-weight: bold;\n"
"    border: 1px solid #2B2B2B;\n"
"    border-radius: 15px;\n"
"    font-family: \"Arial\";\n"
"}\n"
"QPushButton:pressed {\n"
"    padding-top: 2px;\n"
"    padding-left: 2px;\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: #E3DB8F;\n"
"}")

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.groupBox.setTitle("")
        self.word.setText(QCoreApplication.translate("Form", u"TextLabel", None))
        self.word_2.setText(QCoreApplication.translate("Form", u"TextLabel", None))
        self.deleteWord.setText(QCoreApplication.translate("Form", u"Delete", None))
        self.editWord.setText(QCoreApplication.translate("Form", u"Edit", None))
    # retranslateUi

