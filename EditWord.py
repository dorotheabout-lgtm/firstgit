from PySide6.QtWidgets import QWidget
from ui_edit_widget import Ui_Form
import httpx

class EditWordPage(QWidget):
    def __init__(self, mainWindow, wordId):
        super().__init__()
        self.mainWindow = mainWindow

        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.wordId = wordId

        response = httpx.get(f"http://127.0.0.1:8000/words/{wordId}")
        findWord = response.json()["word"]
        word = findWord["word"]
        meaning = findWord["meaning"]
        example = findWord["example"]

        self.ui.wordEntry.setText(word)
        self.ui.meaningEntry.setText(meaning)
        self.ui.exampleEntry.setText(example)

        self.ui.editWord.clicked.connect(self.editWord)

    def editWord(self) :
        word = self.ui.wordEntry.text()
        meaning = self.ui.meaningEntry.text()
        example = self.ui.exampleEntry.text()

        response = httpx.patch(f"http://127.0.0.1:8000/words/{self.wordId}",
                                         json= {"word": word, "meaning": meaning, "example" : example})

        self.mainWindow.ui.stackedWidget.removeWidget(self)
        self.mainWindow.show_home_page()
