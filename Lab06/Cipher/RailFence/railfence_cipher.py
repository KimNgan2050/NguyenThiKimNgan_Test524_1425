import sys
from PyQt5.QtWidgets import QMainWindow, QApplication
from untitled import Ui_MainWindow  # File này tạo ra từ lệnh pyuic5

# 1. PHẦN THUẬT TOÁN (Định nghĩa trực tiếp ở đây để không bị lỗi import)
class RailFenceCipher:
    def rail_fence_encrypt(self, plain_text, num_rails):
        if num_rails <= 1: return plain_text
        rails = [[] for _ in range(num_rails)]
        rail_index, direction = 0, 1
        for char in plain_text:
            rails[rail_index].append(char)
            if rail_index == 0: direction = 1
            elif rail_index == num_rails - 1: direction = -1
            rail_index += direction
        return ''.join(''.join(rail) for rail in rails)

    def rail_fence_decrypt(self, cipher_text, num_rails):
        if num_rails <= 1: return cipher_text
        rail_lengths = [0] * num_rails
        rail_index, direction = 0, 1
        for _ in range(len(cipher_text)):
            rail_lengths[rail_index] += 1
            if rail_index == 0: direction = 1
            elif rail_index == num_rails - 1: direction = -1
            rail_index += direction
        
        rails, start = [], 0
        for length in rail_lengths:
            rails.append(cipher_text[start:start + length])
            start += length
            
        result, rail_index, direction = [], 0, 1
        temp_rails = [list(r) for r in rails]
        for _ in range(len(cipher_text)):
            result.append(temp_rails[rail_index].pop(0))
            if rail_index == 0: direction = 1
            elif rail_index == num_rails - 1: direction = -1
            rail_index += direction
        return ''.join(result)

# 2. PHẦN ĐIỀU KHIỂN GIAO DIỆN
class MyApplication(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        
        # Khởi tạo thuật toán
        self.cipher = RailFenceCipher()
        
        # Kết nối nút bấm theo tên bạn đặt trong Qt Designer
        self.ui.btn_Encrypt.clicked.connect(self.handle_encrypt)
        self.ui.btn_Decrypt.clicked.connect(self.handle_decrypt)

    def handle_encrypt(self):
        # Lấy text và key từ UI
        plaintext = self.ui.txt_plantext.toPlainText()
        try:
            key = int(self.ui.txt_key.toPlainText())
            # Thực hiện mã hóa
            result = self.cipher.rail_fence_encrypt(plaintext, key)
            # Hiển thị kết quả
            self.ui.txt_ciphertext.setPlainText(result)
        except:
            self.ui.txt_ciphertext.setPlainText("Lỗi: Nhập Key là số nguyên!")

    def handle_decrypt(self):
        ciphertext = self.ui.txt_ciphertext.toPlainText()
        try:
            key = int(self.ui.txt_key.toPlainText())
            # Thực hiện giải mã
            result = self.cipher.rail_fence_decrypt(ciphertext, key)
            # Hiển thị kết quả ngược lại
            self.ui.txt_plantext.setPlainText(result)
        except:
            self.ui.txt_plantext.setPlainText("Lỗi: Nhập Key là số nguyên!")

# 3. CHẠY APP
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApplication()
    window.show()
    sys.exit(app.exec_())