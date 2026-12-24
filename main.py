from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
import json, urllib.request, ssl
class Home(BoxLayout):
    def __init__(self,**kw):
        super().__init__(orientation="vertical",padding=20,spacing=12,**kw)
        self.data={"free":["Loading..."],"vip":[],"yesterday":[]}
        try:
            ctx=ssl._create_unverified_context()
            url="https://raw.githubusercontent.com/waltets/Abeko-Yenusu/main/tips.json"
            self.data=json.loads(urllib.request.urlopen(url,context=ctx,timeout=10).read())
        except Exception as e:
            self.data={"free":["Arsenal vs Chelsea - 2:1"],"vip":["VIP tip hidden"],"yesterday":["No results yet"]}
        self.label=Label(text="ABEKO CORRECT SCORES\n\nFREE TIPS:\n"+"\n".join(self.data["free"]),font_size=20,halign="center")
        self.add_widget(self.label)
        self.code=TextInput(hint_text="Enter VIP code (pay 3k)",multiline=False,font_size=20,size_hint_y=None,height=60)
        self.add_widget(self.code)
        b=Button(text="UNLOCK VIP - 3K",font_size=22,size_hint_y=None,height=70)
        b.bind(on_press=self.unlock); self.add_widget(b)
        y=Button(text="YESTERDAY RESULTS",font_size=20,size_hint_y=None,height=60)
        y.bind(on_press=lambda x:setattr(self.label,"text","YESTERDAY:\n"+"\n".join(self.data["yesterday"])))
        self.add_widget(y)
    def unlock(self,x):
        if self.code.text.strip()=="ABEKO3K":
            self.label.text="VIP TIPS:\n"+"\n".join(self.data["vip"])
        else:
            self.label.text="Wrong code\nPay 3k to Abeko for VIP code"
class AbekoApp(App):
    def build(self): return Home()
AbekoApp().run()
