import os
from PIL import Image, ImageFilter
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.image import Image as KvImage
from kivy.core.image import Image as CoreImage
import io

def pil_to_texture(pil_img):
    data = io.BytesIO()
    pil_img.save(data, format="png")
    data.seek(0)
    return CoreImage(data, ext="png").texture

def generate_normal_map(img):
    img = img.convert("RGB")
    gray = img.convert("L")
    edges = gray.filter(ImageFilter.FIND_EDGES)
    b = Image.new("L", img.size, 255)
    return Image.merge("RGB", (gray, edges, b))

class NormalMapRoot(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=20, spacing=10, **kwargs)
        self.status = Label(text="等待处理...", size_hint_y=None, height=50)
        self.add_widget(self.status)
        self.img_norm = KvImage()
        self.add_widget(self.img_norm)
        btn = Button(text="生成法线贴图", size_hint_y=None, height=60)
        btn.bind(on_release=self.process)
        self.add_widget(btn)

    def process(self, *args):
        path = "/storage/emulated/0/Download/test.jpg"
        try:
            img = Image.open(path)
            normal = generate_normal_map(img)
            self.img_norm.texture = pil_to_texture(normal)
            out_path = "/storage/emulated/0/Download/normal_out.png"
            normal.save(out_path)
            self.status.text = f"成功！已存到: {out_path}"
        except Exception as e:
            self.status.text = f"请将图片放在Download并命名test.jpg\n报错: {e}"

class MMDNormalApp(App):
    def build(self):
        return NormalMapRoot()

if __name__ == "__main__":
    MMDNormalApp().run()
