import sys
import httpx
from PySide6.QtWidgets import QApplication, QMainWindow, QListWidgetItem
from PySide6.QtCore import QSize, Signal
from view.ui_main_scene import Ui_MainWindow
import model.AddWord as AddWord, model.EditWord as EditWord
from model.WordWidget import WordItem

class MainWindow(QMainWindow):

    searchRequest = Signal(str)

    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.searchBar.textChanged.connect(self.searchRequest)

        response = httpx.get("http://127.0.0.1:8000/words")
        self.getAllWords(response.json())

        # ساخت صفحه Add Word
        self.add_page = AddWord.AddWordPage(self)

        # اضافه کردن به Stack
        self.ui.stackedWidget.addWidget(self.add_page)

        # دکمه صفحه اصلی
        self.ui.pushButton.clicked.connect(self.show_add_page)

    def show_add_page(self):
        self.ui.stackedWidget.setCurrentWidget(self.add_page)

    def show_home_page(self):
        self.ui.stackedWidget.setCurrentIndex(0)
        response = httpx.get("http://127.0.0.1:8000/words")
        self.getAllWords(response.json())

    def getAllWords(self, words) :
        self.ui.listWidget.clear()
    
        for word in words["words"] :
            item = QListWidgetItem()
            item.setSizeHint(QSize(150, 120))

            widget = WordItem(word["id"])
            widget.deleteRequested.connect(self.deleteWord)
            widget.editRequested.connect(self.editWord)

            widget.ui.word.setText(word["word"])
            widget.ui.word_2.setText(word["meaning"])

            self.ui.listWidget.addItem(item)
            self.ui.listWidget.setItemWidget(item, widget)

    def deleteWord(self, wordId) :
        httpx.delete(f"http://127.0.0.1:8000/words/{wordId}")
        response = httpx.get("http://127.0.0.1:8000/words")
        self.getAllWords(response.json())

    def searchRequest(self, text: str) :
        if text.strip() == "":
            response = httpx.get("http://127.0.0.1:8000/words")
        else:
            response = httpx.get(
                "http://127.0.0.1:8000/words/search",
                params={"q": text}
            )
            self.getAllWords(response.json())

    def editWord(self, wordId) :
        self.edit_page = EditWord.EditWordPage(self, wordId)
        self.ui.stackedWidget.addWidget(self.edit_page)
        self.ui.stackedWidget.setCurrentWidget(self.edit_page)

app = QApplication(sys.argv)

window = MainWindow()
window.show()

app.exec()