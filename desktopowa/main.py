import sys

from PyQt6.QtWidgets import QDialog, QApplication, QFileDialog

from layout import Ui_Dialog

import unittest

class Szyfr_cezara():
    def __init__(self, tekst, klucz):
        self.tekst = tekst
        try:
            self.klucz = int(klucz)
        except ValueError:
            self.klucz = 0

    def szyfrowanie_tekstu(self):
        zaszyfrowany_tekst = ""

        for znak in self.tekst:
            if znak.isalpha():
                start = ord('a') if znak.islower() else ord('A')
                zaszyfrowany_znak = chr((ord(znak) - start + self.klucz) % 26 + start)
                zaszyfrowany_tekst += zaszyfrowany_znak
            else:
                zaszyfrowany_tekst += znak
        return zaszyfrowany_tekst



class MyForm(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.show()
        self.ui.cipherButton.clicked.connect(self.encrypt)
        self.ui.saveButton.clicked.connect(self.save_file)

    def encrypt(self):
        text_input = self.ui.textToCipherEdit.toPlainText()
        key = self.ui.keyEdit.text()

        text_to_encrypt = Szyfr_cezara(text_input, key)
        encrypted_text = text_to_encrypt.szyfrowanie_tekstu()

        self.ui.encryptedEdit.setText(encrypted_text)

    def save_file(self):
        path, _ = QFileDialog.getSaveFileName(self, 'Zapisz plik', '.')
        with open(path, 'w') as file:
            file.write(self.ui.encryptedEdit.toPlainText())



if __name__ == "__main__":
    app = QApplication(sys.argv)
    ex = MyForm()
    sys.exit(app.exec())