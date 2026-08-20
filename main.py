"""
Ramli.Store - versi Kivy
Konversi dari prototipe HTML/CSS/JS ke aplikasi Python + Kivy.

Struktur layar (sama seperti versi web):
1. BerandaScreen   - halaman utama, hero + grid menu
2. CaraKerjaScreen - 4 langkah kerja
3. MasukScreen     - form login (event handling: validasi input)
4. MenuScreen      - drawer navigasi
5. PaketScreen     - daftar paket harga
6. TestimoniScreen - daftar ulasan
7. FaqScreen       - accordion FAQ (event handling: expand/collapse)
8. AkunScreen      - profil pengguna
9. PesananScreen   - riwayat pesanan
"""

from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen, NoTransition
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from kivy.properties import StringProperty, BooleanProperty, ColorProperty
from kivy.core.window import Window

try:
    
    Window.size = (380, 740)
except AttributeError:
    pass

Builder.load_file("ramli.kv")


# ---------------------------------------------------------------------------
# Widget-widget kustom yang bisa diklik (reusable, dipakai lewat ramli.kv)
# ---------------------------------------------------------------------------

class Tile(ButtonBehavior, BoxLayout):
    """Kartu menu di halaman Beranda (Paket Harga, Cara Kerja, dst)."""
    icon = StringProperty("")
    title = StringProperty("")
    subtitle = StringProperty("")


class DrawerItem(ButtonBehavior, BoxLayout):
    """Baris menu di drawer / halaman Akun."""
    icon = StringProperty("")
    title = StringProperty("")
    danger = BooleanProperty(False)


class NavItem(ButtonBehavior, BoxLayout):
    """Item bottom navigation (Beranda / Pesanan / Akun)."""
    icon = StringProperty("")
    title = StringProperty("")
    active = BooleanProperty(False)


class PriceCard(BoxLayout):
    """Kartu paket harga."""
    tier = StringProperty("")
    price = StringProperty("")
    cap = StringProperty("")
    feat1 = StringProperty("")
    feat2 = StringProperty("")
    feat3 = StringProperty("")
    featured = BooleanProperty(False)

    def pilih(self):
        App.get_running_app().tampilkan_popup(
            "Paket dipilih", f"Kamu memilih paket {self.tier} ({self.price}/game)."
        )


class ReviewCard(BoxLayout):
    """Kartu testimoni."""
    name = StringProperty("")
    game = StringProperty("")
    text = StringProperty("")


class OrderCard(BoxLayout):
    """Kartu riwayat pesanan."""
    title = StringProperty("")
    order_id = StringProperty("")
    total = StringProperty("")
    status = StringProperty("Diproses")  # "Diproses" atau "Selesai"

    def status_color(self):
        app = App.get_running_app()
        return app.col_amber if self.status == "Diproses" else app.col_green

    def status_bg(self):
        app = App.get_running_app()
        return app.col_amber_soft if self.status == "Diproses" else app.col_green_soft


class FaqItem(ButtonBehavior, BoxLayout):
    """Satu baris FAQ yang bisa dibuka/ditutup (accordion)."""
    question = StringProperty("")
    answer = StringProperty("")
    expanded = BooleanProperty(False)

    def on_release(self):
        # Event handling: buka item ini, tutup item FAQ lain di layar yang sama
        faq_screen = App.get_running_app().root.get_screen("faq")
        faq_screen.toggle_item(self)


# ---------------------------------------------------------------------------
# Layar-layar aplikasi
# ---------------------------------------------------------------------------

class BerandaScreen(Screen):
    pass


class CaraKerjaScreen(Screen):
    pass


class MasukScreen(Screen):
    """Event handling: validasi form login sederhana."""

    def masuk(self, email, password):
        app = App.get_running_app()
        if not email.strip() or not password.strip():
            app.tampilkan_popup("Gagal masuk", "Email dan kata sandi wajib diisi.")
            return
        if "@" not in email:
            app.tampilkan_popup("Gagal masuk", "Format email tidak valid.")
            return
        app.root.transition.direction = "left"
        app.root.current = "akun"


class MenuScreen(Screen):
    pass


class PaketScreen(Screen):
    pass


class TestimoniScreen(Screen):
    pass


class FaqScreen(Screen):
    def toggle_item(self, item):
        for child in self.ids.faq_list.children:
            if child is not item:
                child.expanded = False
        item.expanded = not item.expanded

    def chat_whatsapp(self):
        App.get_running_app().tampilkan_popup(
            "Chat WhatsApp", "Membuka chat WhatsApp admin Ramli.Store..."
        )


class AkunScreen(Screen):
    pass


class PesananScreen(Screen):
    pass


# ---------------------------------------------------------------------------
# App utama
# ---------------------------------------------------------------------------

class RamliStoreApp(App):
    # Palet warna (setara variabel CSS di versi web), dipakai di ramli.kv lewat app.col_xxx
    col_bg_outer = ColorProperty("#111114")
    col_card = ColorProperty("#FFFFFF")
    col_accent = ColorProperty("#FB7A1E")
    col_accent_dark = ColorProperty("#E9660A")
    col_accent_soft = ColorProperty("#FFF1E6")
    col_ink = ColorProperty("#18181B")
    col_ink_soft = ColorProperty("#52525B")
    col_muted = ColorProperty("#94949C")
    col_border = ColorProperty("#ECECEF")
    col_green = ColorProperty("#15803D")
    col_green_soft = ColorProperty("#DCFCE7")
    col_amber = ColorProperty("#B45309")
    col_amber_soft = ColorProperty("#FEF3C7")
    col_hero = ColorProperty("#0E0E10")

    def build(self):
        self.title = "Ramli.Store"
        sm = ScreenManager(transition=NoTransition())
        sm.add_widget(BerandaScreen(name="beranda"))
        sm.add_widget(CaraKerjaScreen(name="cara_kerja"))
        sm.add_widget(MasukScreen(name="masuk"))
        sm.add_widget(MenuScreen(name="menu"))
        sm.add_widget(PaketScreen(name="paket"))
        sm.add_widget(TestimoniScreen(name="testimoni"))
        sm.add_widget(FaqScreen(name="faq"))
        sm.add_widget(AkunScreen(name="akun"))
        sm.add_widget(PesananScreen(name="pesanan"))
        return sm

    def goto(self, name, direction="left"):
        """Dipanggil dari tombol-tombol di ramli.kv untuk berpindah layar."""
        self.root.transition.direction = direction
        self.root.current = name

    def tampilkan_popup(self, judul, pesan):
        popup = Popup(title=judul, content=Label(text=pesan), size_hint=(0.8, 0.3))
        popup.open()


if __name__ == "__main__":
    RamliStoreApp().run()