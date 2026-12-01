import os
import io
import numpy as np
from PIL import Image, ImageFilter

from kivy.app import App
from kivy.clock import Clock
from kivy.core.image import Image as CoreImage
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.checkbox import CheckBox
from kivy.uix.filechooser import FileChooserListView
from kivy.uix.gridlayout import GridLayout
from kivy.uix.image import Image as KvImage
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.scrollview import ScrollView
from kivy.uix.slider import Slider
from kivy.uix.spinner import Spinner
from kivy.utils import platform

def generate_normal_map(img, strength=2.0, blur_radius=0.0,
                        flip_green=True, gray_mode="luminance"):
    img = img.convert("RGB")
    if gray_mode == "luminance":
        gray = np.asarray(img.convert("L"), dtype=np.float32) / 255.0
    else:
        gray = np.asarray(img, dtype=np.float32).mean(axis=2) / 255.0

    if blur_radius > 0:
        gi = Image.fromarray((gray * 255).clip(0, 255).astype(np.uint8))
        gi = gi.filter(ImageFilter.GaussianBlur(radius=blur_radius))
        gray = np.asarray(gi, dtype=np.float32) / 255.0

    Kx = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], dtype=np.float32)
    Ky = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]], dtype=np.float32)

    h, w = gray.shape
    padded = np.pad(gray, ((1, 1), (1, 1)), mode="edge")
    gx = np.zeros_like(gray)
    gy = np.zeros_like(gray)
    for i in range(3):
        for j in range(3):
            gx += Kx[i, j] * padded[i:i + h, j:j + w]
            gy += Ky[i, j] * padded[i:i + h, j:j + w]

    nx = -gx * strength
    ny = -gy * strength
    nz = np.ones_like(gray)
    length = np.sqrt(nx * nx + ny * ny + nz * nz)
    length[length == 0] = 1.0
    nx /= length; ny /= length; nz /= length

    r = (nx * 0.5 + 0.5) * 255.0
    g = (ny * 0.5 + 0.5) * 255.0
    b = (nz * 0.5 + 0.5) * 255.0
    if flip_green:
        g = 255.0 - g

    out = np.stack([r, g, b], axis=2).clip(0, 255).astype(np.uint8)
    return Image.fromarray(out)

def pil_to_texture(pil_img):
    data = io.BytesIO()
    pil_img.save(data, format="png")
    data.seek(0)
    return CoreImage(data, ext="png").texture

class NormalMapRoot(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=dp(8), spacing=dp(6), **kwargs)
        self.original_pil = None
        self.normal_pil_full = None
        self.current_stem = "normal"
        self._preview_event = None
        self._chooser = None
        self._build_ui()

    def _build_ui(self):
        self.status = Label(text="打开一张 MMD 贴图开始", size_hint_y=None,
                            height=dp(32), font_size="13sp")
        self.add_widget(self.status)

        preview = BoxLayout(size_hint_y=0.48, spacing=dp(6))
        self.img_orig = KvImage(allow_stretch=True, keep_ratio=True)
        self.img_norm = KvImage(allow_stretch=True, keep_ratio=True)
        box1 = BoxLayout(orientation="vertical")
        box1.add_widget(Label(text="原图", size_hint_y=None, height=dp(22), font_size="12sp"))
        box1.add_widget(self.img_orig)
        box2 = BoxLayout(orientation="vertical")
        box2.add_widget(Label(text="法线图", size_hint_y=None, height=dp(22), font_size="12sp"))
        box2.add_widget(self.img_norm)
        preview.add_widget(box1)
        preview.add_widget(box2)
        self.add_widget(preview)

        btns = BoxLayout(size_hint_y=None, height=dp(48), spacing=dp(6))
        b_open = Button(text="打开贴图", font_size="14sp")
        b_open.bind(on_release=self.open_image)
        b_save = Button(text="保存/分享", font_size="14sp")
        b_save.bind(on_release=self.save_normal)
        btns.add_widget(b_open)
        btns.add_widget(b_save)
        self.add_widget(btns)

        scroll = ScrollView(size_hint_y=0.3)
        grid = GridLayout(cols=2, spacing=dp(4), size_hint_y=None, padding=dp(2))
        grid.bind(minimum_height=grid.setter("height"))

        grid.add_widget(Label(text="强度", font_size="12sp", size_hint_x=0.3))
        self.sl_strength = Slider(min=1, max=100, value=20)
        self.sl_strength.bind(value=self.on_param_change)
        grid.add_widget(self.sl_strength)

        grid.add_widget(Label(text="模糊半径", font_size="12sp", size_hint_x=0.3))
        self.sl_blur = Slider(min=0, max=200, value=0)
        self.sl_blur.bind(value=self.on_param_change)
        grid.add_widget(self.sl_blur)

        grid.add_widget(Label(text="灰度模式", font_size="12sp", size_hint_x=0.3))
        self.sp_gray = Spinner(text="亮度", values=("亮度", "平均值"),
                               size_hint_y=None, height=dp(36))
        self.sp_gray.bind(text=self.on_param_change)
        grid.add_widget(self.sp_gray)

        grid.add_widget(Label(text="DirectX 绿通道", font_size="12sp", size_hint_x=0.3))
        self.cb_flip = CheckBox(active=True)
        self.cb_flip.bind(active=self.on_param_change)
        grid.add_widget(self.cb_flip)

        scroll.add_widget(grid)
        self.add_widget(scroll)

    def on_param_change(self, *args):
        if self.original_pil is None:
            return
        if self._preview_event:
            self._preview_event.cancel()
        self._preview_event = Clock.schedule_once(lambda dt: self.update_preview(), 0.25)

    def _params(self):
        return dict(
            strength=self.sl_strength.value / 10.0,
            blur_radius=self.sl_blur.value / 10.0,
            flip_green=self.cb_flip.active,
            gray_mode="luminance" if self.sp_gray.text == "亮度" else "average",
        )

    def update_preview(self):
        if self.original_pil is None:
            return
        try:
            thumb = self.original_pil.copy()
            thumb.thumbnail((512, 512))
            normal = generate_normal_map(thumb, **self._params())
            self.img_norm.texture = pil_to_texture(normal)
            self.status.text = "预览已更新（保存时为全分辨率）"
        except Exception as e:
            self.status.text = f"生成失败: {e}"

    def open_image(self, *args):
        if platform == "android":
            try:
                from androidstorage4kivy import Chooser
                self._chooser = Chooser(self._on_chooser_result)
                self._chooser.choose_content("image/*")
                return
            except Exception as e:
                self.status.text = f"系统选择器不可用，改用内置浏览: {e}"
        self._pick_file_desktop()

    def _on_chooser_result(self, shared_list):
        if not shared_list:
            return
        try:
            path = shared_list[0].copy_to_private()
            self.load_image(path)
        except Exception as e:
            self.status.text = f"读取失败: {e}"

    def _pick_file_desktop(self):
        content = BoxLayout(orientation="vertical")
        fc = FileChooserListView(
            path=os.path.expanduser("~"),
            filters=["*.png", "*.jpg", "*.jpeg", "*.bmp", "*.tga"],
        )
        content.add_widget(fc)
        row = BoxLayout(size_hint_y=None, height=dp(48), spacing=dp(6))
        ok = Button(text="打开")
        cancel = Button(text="取消")
        row.add_widget(ok)
        row.add_widget(cancel)
        content.add_widget(row)
        popup = Popup(title="选择贴图", content=content, size_hint=(0.95, 0.95))

        def _ok(*_):
            if fc.selection:
                popup.dismiss()
                self.load_image(fc.selection[0])

        ok.bind(on_release=_ok)
        cancel.bind(on_release=lambda *_: popup.dismiss())
        popup.open()

    def load_image(self, path):
        try:
            img = Image.open(path)
            img.load()
            self.original_pil = img
            self.current_stem = os.path.splitext(os.path.basename(path))[0]
            self.img_orig.texture = pil_to_texture(img)
            self.status.text = f"已加载: {os.path.basename(path)}  ({img.size[0]}x{img.size[1]})"
            self.update_preview()
        except Exception as e:
            self.status.text = f"无法打开: {e}"

    def save_normal(self, *args):
        if self.original_pil is None:
            self.status.text = "请先打开贴图"
            return
        try:
            self.status.text = "正在生成全分辨率法线图…"
            Clock.schedule_once(lambda dt: self._do_save(), 0.05)
        except Exception as e:
            self.status.text = f"失败: {e}"

    def _do_save(self):
        try:
            self.normal_pil_full = generate_normal_map(self.original_pil, **self._params())
        except Exception as e:
            self.status.text = f"生成失败: {e}"
            return

        filename = f"{self.current_stem}_n.png"

        if platform == "android":
            out_dir = App.get_running_app().user_data_dir
            os.makedirs(out_dir, exist_ok=True)
            out_path = os.path.join(out_dir, filename)
            self.normal_pil_full.save(out_path)
            try:
                from androidstorage4kivy import ShareSheet
                ShareSheet().share_file(out_path)
                self.status.text = f"已生成 {filename}，请用系统分享保存"
            except Exception as e:
                self.status.text = f"已保存到应用目录: {out_path} ({e})"
        else:
            self._save_desktop(filename)

    def _save_desktop(self, filename):
        content = BoxLayout(orientation="vertical")
        fc = FileChooserListView(path=os.path.expanduser("~"), dirselect=True)
        content.add_widget(fc)
        row = BoxLayout(size_hint_y=None, height=dp(48), spacing=dp(6))
        ok = Button(text="保存到此处")
        cancel = Button(text="取消")
        row.add_widget(ok)
        row.add_widget(cancel)
        content.add_widget(row)
        popup = Popup(title=f"保存为 {filename}", content=content, size_hint=(0.95, 0.95))

        def _ok(*_):
            if not fc.selection:
                return
            out = os.path.join(fc.selection[0], filename)
            self.normal_pil_full.save(out)
            self.status.text = f"已保存: {out}"
            popup.dismiss()

        ok.bind(on_release=_ok)
        cancel.bind(on_release=lambda *_: popup.dismiss())
        popup.open()

class MMDNormalApp(App):
    def build(self):
        self.title = "MMD NormalMap"
        return NormalMapRoot()

if __name__ == "__main__":
    MMDNormalApp().run()
