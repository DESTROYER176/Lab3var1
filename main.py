import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                               QHBoxLayout, QPushButton, QLabel, QGridLayout,
                               QMessageBox, QMenuBar, QMenu)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QAction


class TicTacToeGame(QMainWindow):
    def __init__(self):
        super().__init__()
        self.board_size = 3
        self.current_player = "X"
        self.game_board = []
        self.buttons = []
        self.game_active = True

        self.init_ui()
        self.create_game_board()

    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)

        self.status_label = QLabel("Ход игрока: X")
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setFont(QFont("Arial", 14, QFont.Bold))
        main_layout.addWidget(self.status_label)

        self.game_container = QWidget()
        self.grid_layout = QGridLayout(self.game_container)
        self.grid_layout.setSpacing(2)
        main_layout.addWidget(self.game_container)

        self.reset_button = QPushButton("Новая игра")
        self.reset_button.clicked.connect(self.reset_game)
        main_layout.addWidget(self.reset_button)

        self.create_menu()

        self.setWindowTitle("Крестики-нолики")
        self.resize(400, 450)

    def create_menu(self):
        menubar = self.menuBar()

        file_menu = menubar.addMenu("Файл")

        new_game_action = QAction("Новая игра", self)
        new_game_action.triggered.connect(self.reset_game)
        file_menu.addAction(new_game_action)

        file_menu.addSeparator()

        exit_action = QAction("Выход", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        help_menu = menubar.addMenu("Помощь")

        about_action = QAction("О программе", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)

    def create_game_board(self):
        try:
            self.clear_game_board()

            self.game_board = [['' for _ in range(self.board_size)]
                               for _ in range(self.board_size)]

            self.buttons = []
            button_size = 80

            for row in range(self.board_size):
                row_buttons = []
                for col in range(self.board_size):
                    button = QPushButton('')
                    button.setFont(QFont("Arial", 24))
                    button.setFixedSize(button_size, button_size)
                    button.clicked.connect(lambda checked, r=row, c=col: self.make_move(r, c))
                    self.grid_layout.addWidget(button, row, col)
                    row_buttons.append(button)
                self.buttons.append(row_buttons)

            self.grid_layout.update()
            self.reset_game_state()

        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Ошибка при создании поля: {str(e)}")

    def clear_game_board(self):
        for i in reversed(range(self.grid_layout.count())):
            widget = self.grid_layout.itemAt(i).widget()
            if widget is not None:
                widget.deleteLater()

        self.buttons = []

    def reset_game_state(self):
        self.current_player = "X"
        self.game_active = True
        self.status_label.setText("Ход игрока: X")

        if self.game_board:
            for row in range(self.board_size):
                for col in range(self.board_size):
                    self.game_board[row][col] = ''
                    if row < len(self.buttons) and col < len(self.buttons[row]):
                        self.buttons[row][col].setText('')

    def reset_game(self):
        try:
            self.reset_game_state()
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Ошибка при сбросе игры: {str(e)}")

    def make_move(self, row, col):
        try:
            if not self.game_active:
                return

            if (row >= len(self.game_board) or col >= len(self.game_board[0]) or
                    row < 0 or col < 0):
                return

            if self.game_board[row][col] != '':
                return

            self.game_board[row][col] = self.current_player

            if row < len(self.buttons) and col < len(self.buttons[row]):
                self.buttons[row][col].setText(self.current_player)

            if self.check_win(row, col):
                self.game_active = False
                QMessageBox.information(self, "Победа!",
                                        f"Игрок {self.current_player} победил!")
                self.status_label.setText(f"Победил: {self.current_player}")
                return

            if self.check_draw():
                self.game_active = False
                QMessageBox.information(self, "Ничья!",
                                        "Игра окончена вничью!")
                self.status_label.setText("Ничья!")
                return

            self.current_player = "O" if self.current_player == "X" else "X"
            self.status_label.setText(f"Ход игрока: {self.current_player}")

        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Ошибка при выполнении хода: {str(e)}")

    def check_win(self, row, col):
        try:
            player = self.game_board[row][col]
            if player == '':
                return False

            if (self.game_board[row][0] == player and
                    self.game_board[row][1] == player and
                    self.game_board[row][2] == player):
                return True

            if (self.game_board[0][col] == player and
                    self.game_board[1][col] == player and
                    self.game_board[2][col] == player):
                return True

            if row == col:
                if (self.game_board[0][0] == player and
                        self.game_board[1][1] == player and
                        self.game_board[2][2] == player):
                    return True

            if row + col == 2:
                if (self.game_board[0][2] == player and
                        self.game_board[1][1] == player and
                        self.game_board[2][0] == player):
                    return True

            return False

        except Exception as e:
            print(f"Ошибка при проверке победы: {e}")
            return False

    def check_draw(self):
        try:
            for row in range(3):
                for col in range(3):
                    if self.game_board[row][col] == '':
                        return False
            return True
        except Exception as e:
            print(f"Ошибка при проверке ничьей: {e}")
            return False

    def show_about(self):
        QMessageBox.about(self, "О программе",
                          "Крестики-нолики\n\n"
                          "Классическая игра на поле 3x3\n"
                          "Игроки по очереди ставят X и O\n"
                          "Побеждает тот, кто первым соберет 3 в ряд\n\n"
                          "Управление:\n"
                          "- Нажимайте на клетки поля, чтобы сделать ход\n"
                          "- Для новой игры нажмите 'Новая игра'")

    def closeEvent(self, event):
        reply = QMessageBox.question(self, 'Подтверждение выхода',
                                     'Вы уверены, что хотите выйти?',
                                     QMessageBox.Yes | QMessageBox.No,
                                     QMessageBox.No)

        if reply == QMessageBox.Yes:
            event.accept()
        else:
            event.ignore()


def main():
    try:
        app = QApplication(sys.argv)

        def handle_exception(exc_type, exc_value, exc_traceback):
            QMessageBox.critical(None, "Критическая ошибка",
                                 f"Произошла ошибка:\n{str(exc_value)}")
            sys.__excepthook__(exc_type, exc_value, exc_traceback)

        sys.excepthook = handle_exception

        game = TicTacToeGame()
        game.show()

        return app.exec()

    except Exception as e:
        print(f"Критическая ошибка при запуске: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())