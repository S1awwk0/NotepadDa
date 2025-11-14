from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QTextEdit, 
                           QPushButton, QLabel, QTabWidget, QWidget)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

class Help(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Руководство пользователя")
        self.setModal(True)
        self.resize(600, 500)
        
        layout = QVBoxLayout()
        
        # Создаем вкладки
        tabs = QTabWidget()
        
        # Вкладка "Основы"
        basics_tab = QWidget()
        basics_layout = QVBoxLayout()
        basics_text = QTextEdit()
        basics_text.setReadOnly(True)
        basics_text.setHtml("""
        <h2>Начало Работы</h2>
        <h3>Создание нового файла</h3>
        <p>Для создания нового файла выберите Файл → Новый файл или нажмите Ctrl+N</p>
    
        <h3>Открытие файла</h3>
        <p>Для открытия существующего файла выберите Файл → Открыть файл или нажмите Ctrl+O</p>
        
        <h3>Сохранение файла</h3>
        <p>Для сохранения файла выберите Файл → Сохранить файл или нажмите Ctrl+S</p>
        <p>Для сохранения под новым именем выберите Файл → Сохранить как или нажмите Ctrl+Alt+S</p>
        """)
        basics_layout.addWidget(basics_text)
        basics_tab.setLayout(basics_layout)
        
        # Вкладка "Горячие клавиши"
        shortcuts_tab = QWidget()
        shortcuts_layout = QVBoxLayout()
        shortcuts_text = QTextEdit()
        shortcuts_text.setReadOnly(True)
        shortcuts_text.setHtml("""
        <h2>Горячие клавиши</h2>
        <table border="1" style="border-collapse: collapse; width: 100%;">
        <tr><th>Действие</th><th>Сочетание клавиш</th></tr>
        <tr><td>Новый файл</td><td>Ctrl + N</td></tr>
        <tr><td>Открыть файл</td><td>Ctrl + O</td></tr>
        <tr><td>Сохранить файл</td><td>Ctrl + S</td></tr>
        <tr><td>Сохранить как</td><td>Ctrl + Shift + S</td></tr>
        <tr><td>Отменить</td><td>Ctrl + Z</td></tr>
        <tr><td>Вернуть</td><td>Ctrl + Y</td></tr>
        <tr><td>Выделить все</td><td>Ctrl + A</td></tr>
        <tr><td>Копировать</td><td>Ctrl + C</td></tr>
        <tr><td>Вставить</td><td>Ctrl + V</td></tr>
        <tr><td>Вырезать</td><td>Ctrl + X</td></tr>
        <tr><td>Структура HTML</td><td>Ctrl + 1</td></tr>
        <tr><td>Структура PYQT6</td><td>Ctrl + 2</td></tr>
        </table>
        """)
        shortcuts_layout.addWidget(shortcuts_text)
        shortcuts_tab.setLayout(shortcuts_layout)
        
        
        # Добавляем вкладки
        tabs.addTab(basics_tab, "Основы")
        tabs.addTab(shortcuts_tab, "Горячие клавиши")

        
        layout.addWidget(tabs)
        
        # Кнопка закрытия
        close_btn = QPushButton("Закрыть")
        close_btn.clicked.connect(self.close)
        layout.addWidget(close_btn)
        
        self.setLayout(layout)

class About(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("О программе")
        self.setModal(True)
        self.resize(400, 300)
        
        layout = QVBoxLayout()
        
        # Заголовок
        title = QLabel("Текстовый редактор")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title.setFont(title_font)
        
        # Версия
        version = QLabel("Pre-Alpha 1.2")
        version.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Описание
        description = QTextEdit()
        description.setReadOnly(True)
        description.setHtml("""
        <p>Простой и удобный текстовый редактор с поддержкой:</p>
        <ul>
        <li>Создания и редактирования текстовых файлов</li>
        <li>Базового форматирования текста</li>
        <li>Есть базовые структуры для ваших программ<li>
        </ul>
        
        <p><b>Разработчик:</b> Давид Хадеев</p>
        <p><b>Дата билда:</b> 15.11.2025</p>
        """)
        
        # Кнопка закрытия
        close_btn = QPushButton("Закрыть")
        close_btn.clicked.connect(self.close)
        
        layout.addWidget(title)
        layout.addWidget(version)
        layout.addWidget(description)
        layout.addWidget(close_btn)
        
        self.setLayout(layout)