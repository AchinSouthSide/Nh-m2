import sys
import random
from PyQt5 import QtWidgets, QtCore
from DANGNHAP_ui import Ui_DangNhap  # Tên class trong file DANGNHAP_ui.py
from F35_ui import Ui_F35Window      # Tên class trong file F35_ui.py

class LoginWindow(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_DangNhap()
        self.ui.setupUi(self)
        self.ui.btnLogin.clicked.connect(self.handle_login)

    def handle_login(self):
        # Đơn giản, không kiểm tra tài khoản
        if self.ui.username.text() and self.ui.password.text():
            self.accept()
        else:
            QtWidgets.QMessageBox.warning(self, "Lỗi", "Vui lòng nhập đầy đủ thông tin.")

class F35Game(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_F35Window()
        self.ui.setupUi(self)

        self.multiplier = 1.00
        self.running = False
        self.bet_amount = 0
        self.cash_out = False

        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self.update_multiplier)

        self.ui.btnBet100.clicked.connect(lambda: self.place_bet(100))
        self.ui.btnBet1000.clicked.connect(lambda: self.place_bet(1000))
        self.ui.btnCancel.clicked.connect(self.cancel_bet)
        self.ui.btnStop.clicked.connect(self.stop_bet)

    def place_bet(self, amount):
        if not self.running:
            self.bet_amount = amount
            self.multiplier = 1.00
            self.ui.lblStatus.setText(f"Đang cược {amount} VND - Hệ số: {self.multiplier:.2f}")
            self.running = True
            self.cash_out = False
            self.timer.start(100)
        else:
            self.ui.lblStatus.setText("✈️ Máy bay đang bay... Không thể cược thêm!")

    def update_multiplier(self):
        self.multiplier += round(random.uniform(0.05, 0.2), 2)
        self.ui.lblStatus.setText(f"Hệ số hiện tại: {self.multiplier:.2f}")

        # Tăng rủi ro khi hệ số cao
        if random.random() < 0.02 + self.multiplier * 0.01:
            self.timer.stop()
            self.running = False
            if self.cash_out:
                win = int(self.bet_amount * self.multiplier)
                self.ui.lblStatus.setText(f"💰 Bạn rút được: {win} VND")
            else:
                self.ui.lblStatus.setText("💥 Máy bay bị bắn hạ! Bạn mất cược 😢")

    def cancel_bet(self):
        if not self.running:
            self.bet_amount = 0
            self.ui.lblStatus.setText("Đã hủy cược.")
        else:
            self.ui.lblStatus.setText("Không thể hủy khi máy bay đang bay!")

    def stop_bet(self):
        if self.running:
            self.cash_out = True
            self.timer.stop()
            win = int(self.bet_amount * self.multiplier)
            self.ui.lblStatus.setText(f"✅ Đã rút: {win} VND")
            self.running = False

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    login = LoginWindow()
    if login.exec_() == QtWidgets.QDialog.Accepted:
        window = F35Game()
        window.show()
        sys.exit(app.exec_())
