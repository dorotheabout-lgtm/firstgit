# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'edit_widget.ui'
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
from PySide6.QtWidgets import (QApplication, QLineEdit, QPushButton, QSizePolicy,
    QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(401, 300)
        Form.setAutoFillBackground(False)
        Form.setStyleSheet(u"QWidget {\n"
"	background-color: #DCDCDC;\n"
"}")
        self.wordEntry = QLineEdit(Form)
        self.wordEntry.setObjectName(u"wordEntry")
        self.wordEntry.setGeometry(QRect(50, 20, 291, 41))
        self.wordEntry.setStyleSheet(u"QLineEdit {\n"
"    background-color: #C7E3C9;\n"
"    color: #1E1E1E;\n"
"    padding: 8px;\n"
"    font-size: 14px;\n"
"    font-weight: bold;\n"
"    border: 1px solid #2B2B2B;\n"
"    border-radius: 18px;\n"
"    font-family: \"Arial\";\n"
"}")
        self.wordEntry.setPlaceholderText(u"Word...")
        self.editWord = QPushButton(Form)
        self.editWord.setObjectName(u"editWord")
        self.editWord.setGeometry(QRect(130, 240, 111, 41))
        self.editWord.setStyleSheet(u"QPushButton {\n"
"    background-color: #EDE7AE;\n"
"    color: #1E1E1E;\n"
"    font-size: 17px;\n"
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
        self.meaningEntry = QLineEdit(Form)
        self.meaningEntry.setObjectName(u"meaningEntry")
        self.meaningEntry.setGeometry(QRect(50, 70, 291, 41))
        self.meaningEntry.setStyleSheet(u"QLineEdit {\n"
"    background-color: #C7E3C9;\n"
"    color: #1E1E1E;\n"
"    padding: 8px;\n"
"    font-size: 14px;\n"
"    font-weight: bold;\n"
"    border: 1px solid #2B2B2B;\n"
"    border-radius: 18px;\n"
"    font-family: \"Arial\";\n"
"}")
        self.meaningEntry.setPlaceholderText(u"meaning....")
        self.exampleEntry = QLineEdit(Form)
        self.exampleEntry.setObjectName(u"exampleEntry")
        self.exampleEntry.setGeometry(QRect(50, 120, 291, 81))
        self.exampleEntry.setStyleSheet(u"QLineEdit {\n"
"    background-color: #C7E3C9;\n"
"    color: #1E1E1E;\n"
"    padding: 8px;\n"
"    font-size: 14px;\n"
"    font-weight: bold;\n"
"    border: 1px solid #2B2B2B;\n"
"    border-radius: 18px;\n"
"    font-family: \"Arial\";\n"
"}")
        self.exampleEntry.setPlaceholderText(u"example...")

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.wordEntry.setText("")
        self.editWord.setText(QCoreApplication.translate("Form", u"Edit word", None))
        self.meaningEntry.setText("")
        self.exampleEntry.setText("")
    # retranslateUi

