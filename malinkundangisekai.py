import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton

class NovelApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Isekai Malin Kundang")
        self.setGeometry(100, 100, 600, 400)

        self.layout = QVBoxLayout()

        self.text = QLabel("")
        self.text.setWordWrap(True)

        self.btn1 = QPushButton()
        self.btn2 = QPushButton()

        self.layout.addWidget(self.text)
        self.layout.addWidget(self.btn1)
        self.layout.addWidget(self.btn2)

        self.setLayout(self.layout)

        # 📚 DATA CERITA (SEMUA DI SINI)
        self.story = {

            "scene0": {
                    "text": "Angin laut menyapu wajahku saat aku terbangun di sebuah pantai asing di Sumatera Barat, dengan suara ombak yang terasa begitu nyata seolah bukan mimpi. Di kejauhan, kulihat seorang anak laki-laki membantu ibunya di depan gubuk sederhana, dan ketika wanita itu memanggil namanyaalinjantungku langsung berdegup kencang karena aku sadar aku telah terlempar ke dalam kisah Malin Kundang. Jika semua ini benar, maka anak itu akan tumbuh menjadi sosok yang durhaka dan berakhir sebagai batu, namun kali ini aku tidak akan membiarkannya terjadi; apa pun yang harus kulakukan, aku akan mengubah takdir Malin menjadi anak yang berbakti kepada ibunya.", 
                "choices":[
                    ("selanjutnya", "scene1")
                ]
            },

            "scene1": {
                "text": "Kamu terbangun di pantai dan melihat Malin kecil.",
                "choices": [
                    ("Mendekat", "scene2A"),
                    ("Mengamati", "scene2B")
                ]
            },

            "scene2A": {
                "text": "Kamu mulai dekat dengan Malin.",
                "choices": [
                    ("Jadi teman", "scene3A"),
                    ("Beri nasihat", "scene3B")
                ]
            },

            "scene2B": {
                "text": "Kamu mengamati dan ketahuan.",
                "choices": [
                    ("Pura-pura tersesat", "scene3C"),
                    ("Pergi", "ending_buruk")
                ]
            },

            "scene3A": {
                "text": "Malin ingin merantau.",
                "choices": [
                    ("Dukung", "ending_baik"),
                    ("Larang", "ending_damai")
                ]
            },

            "scene3B": {
                "text": "Malin mulai berpikir.",
                "choices": [
                    ("Yakinkan", "ending_baik"),
                    ("Biarkan", "ending_buruk")
                ]
            },

            "scene3C": {
                "text": "Hubungan netral.",
                "choices": [
                    ("Dukung", "ending_baik"),
                    ("Larang", "ending_damai")
                ]
            },

            "ending_baik": {
                "text": "🌟 Malin tidak menjadi batu dan tetap berbakti.",
                "choices": [
                    ("Main Lagi", "scene1"),
                    ("Keluar", "exit")
                ]
            },

            "ending_damai": {
                "text": "🕊️ Malin hidup sederhana bersama ibunya.",
                "choices": [
                    ("Main Lagi", "scene1"),
                    ("Keluar", "exit")
                ]
            },

            "ending_buruk": {
                "text": "💔 Malin menjadi batu.",
                "choices": [
                    ("Main Lagi", "scene1"),
                    ("Keluar", "exit")
                ]
            }
        }

        self.current_scene = "scene0"
        self.update_scene()
    def update_scene(self):
        scene = self.story[self.current_scene]

        self.text.setText(scene["text"])

        choices = scene["choices"]

        # Reset tombol
        self.btn1.hide()
        self.btn2.hide()

        # Tombol 1
        if len(choices) >= 1:
            self.btn1.setText(choices[0][0])
            self.btn1.show()
            self.btn1.clicked.connect(lambda: self.next_scene(choices[0][1]))

        # Tombol 2
        if len(choices) >= 2:
            self.btn2.setText(choices[1][0])
            self.btn2.show()
            self.btn2.clicked.connect(lambda: self.next_scene(choices[1][1]))
    def next_scene(self, next_scene):
        try:
            self.btn1.clicked.disconnect()
        except:
            pass

        try:
            self.btn2.clicked.disconnect()
        except:
            pass

        if next_scene == "exit":
            self.close()
        else:
            self.current_scene = next_scene
            self.update_scene()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = NovelApp()
    window.show()
    sys.exit(app.exec_())