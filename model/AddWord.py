from PySide6.QtWidgets import QWidget
from view.ui_add_word_scene import Ui_Form
import httpx

class AddWordPage(QWidget):
    def __init__(self, mainWindow):
        super().__init__()
        self.mainWindow = mainWindow

        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.ui.addWord.clicked.connect(self.addWord)

    def addWord(self) :
        word = self.ui.wordEntry.text()
        meaning = self.ui.meaningEntry.text()
        example = self.ui.exampleEntry.text()

        response = httpx.post("http://127.0.0.1:8000/words", json={"word" : word, "meaning" : meaning, "example" : example})

        self.ui.wordEntry.setText("")
        self.ui.meaningEntry.setText("")
        self.ui.exampleEntry.setText("")
        
        if response.status_code == 200:
            self.mainWindow.show_home_page()
