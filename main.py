import sys
import os
from PyQt6.QtWidgets import QApplication, QMainWindow, QFileDialog, QMessageBox
from PyQt6.uic import loadUi
from about import Help, About

class NotepadD(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # Определяем путь к UI файлу для PyInstaller
        if getattr(sys, 'frozen', False):
            # Если приложение собрано в exe
            base_path = sys._MEIPASS
        else:
            # Если запуск из исходного кода
            base_path = os.path.dirname(__file__)
        
        ui_file = os.path.join(base_path, 'notepadD.ui')
        loadUi(ui_file, self)
        
        self.current_file = None
        self.setup_connections()
    
    def setup_connections(self):
        self.actionNew.triggered.connect(self.new_file)
        self.actionNew.setShortcut("Ctrl+N")

        self.actionOpen.triggered.connect(self.open_file)
        self.actionOpen.setShortcut("Ctrl+O")

        self.actionSave.triggered.connect(self.save_file)
        self.actionSave.setShortcut("Ctrl+S")

        self.actionSaveAs.triggered.connect(self.save_as_file)
        self.actionSaveAs.setShortcut("Ctrl+Alt+S")

        self.actionUndo.triggered.connect(self.textEdit.undo)
        self.actionUndo.setShortcut("Ctrl+Z")

        self.actionRedo.triggered.connect(self.textEdit.redo)
        self.actionRedo.setShortcut("Ctrl+Y")

        self.actionHTML.triggered.connect(self.htmlconstuction)
        self.actionHTML.setShortcut("Ctrl+1")

        self.actionPyQt6.triggered.connect(self.pyqtconstuction)
        self.actionPyQt6.setShortcut("Ctrl+2")

        self.actionAbout.triggered.connect(self.show_about)

        self.actionHelp.triggered.connect(self.show_help)

    def show_help(self):
        help_window = Help(self)
        help_window.exec()
    
    def show_about(self):
        about_window = About(self)
        about_window.exec()

    def new_file(self):
        if self.textEdit.toPlainText().strip() != "":
            reply = QMessageBox.question(
                self,
                'Подтверждение действия',
                'Все несохраненные данные будут потеряны. Продолжить?',
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            if reply == QMessageBox.StandardButton.No:
                return
        self.textEdit.clear()
        self.current_file = None
        self.setWindowTitle('Текстовый редактор - Без имени')
    
    def open_file(self):
        if self.textEdit.toPlainText().strip() != "":
            reply = QMessageBox.question(
                self,
                'Подтверждение действия',
                'Все несохраненные данные будут потеряны. Продолжить?',
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            if reply == QMessageBox.StandardButton.No:
                return
        filename, ok = QFileDialog.getOpenFileName(
            self, "Открыть файл", "", "Текстовые файлы (*.txt);;Все файлы (*)"
        )
        if filename:
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    content = f.read()
                    self.textEdit.setText(content)
                    self.current_file = filename
                    self.setWindowTitle(f'Текстовый редактор - {filename}')
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Не удалось открыть файл: {str(e)}")
    
    def save_file(self):
        if self.current_file:
            try:
                with open(self.current_file, 'w', encoding='utf-8') as f:
                    content = self.textEdit.toPlainText()
                    f.write(content)
                QMessageBox.information(self, "Успех", "Файл успешно сохранен!")
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Не удалось сохранить файл: {str(e)}")
        else:
            self.save_as_file()
    
    def save_as_file(self):
        filename, ok = QFileDialog.getSaveFileName(
            self, "Сохранить файл как", "", "Текстовые файлы (*.txt);;Все файлы (*);;Python (*.py);;HTML-file (*.html)"
        )
        if filename:
            if not filename.endswith('.txt'):
                filename += '.txt'
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    content = self.textEdit.toPlainText()
                    f.write(content)
                self.current_file = filename
                self.setWindowTitle(f'Текстовый редактор - {filename}')
                QMessageBox.information(self, "Успех", "Файл успешно сохранен!")
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Не удалось сохранить файл: {str(e)}")

    def pyqtconstuction(self):
        pyqt_code = '''import sys

from PyQt6.QtWidgets import QApplication, QWidget


class Example(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setGeometry(300, 300, 300, 300)
        self.setWindowTitle('Первая программа')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Example()
    ex.show()
    sys.exit(app.exec())
'''
        self.textEdit.insertPlainText(pyqt_code)

    
    def htmlconstuction(self):
        html_code = '''<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01//EN">
<html>
 <head>
  <meta http-equiv="Content-Type" content="text/html; charset=utf-8">
  <title>Пример веб-страницы</title>
 </head>
 <body>
 </body>
</html>'''
        self.textEdit.insertPlainText(html_code)



def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    editor = NotepadD()
    editor.show()
    sys.exit(app.exec())

if __name__ == '__main__':
    main()