from PySide6.QtWidgets import QWidget
from view.ui_word_widget import Ui_Form
from PySide6.QtCore import Signal

class WordItem(QWidget):

    deleteRequested = Signal(int)
    editRequested = Signal(int)

    def __init__(self, wordId):
        super().__init__()

        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.wordId = wordId
        
        self.ui.deleteWord.clicked.connect(lambda: self.deleteRequested.emit(wordId))
        self.ui.editWord.clicked.connect(lambda: self.editRequested.emit(wordId))