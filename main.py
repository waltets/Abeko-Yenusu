from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
class Shop(BoxLayout):
    def __init__(self,**kw):
        super().__init__(orientation="vertical",padding=20,spacing=15,**kw)
        self.total=0
        self.label=Label(text="ABEKO SHOP\nTotal: UGX 0",font_size=28)
        self.add_widget(self.label)
        for name,price in [("Rice",4000),("Sugar",3500),("Soap",2000)]:
            b=Button(text=f"Add {name} - UGX {price}",font_size=22)
            b.bind(on_press=lambda x,p=price,n=name:self.add(p,n))
            self.add_widget(b)
    def add(self,p,n):
        self.total+=p
        self.label.text=f"Added {n}\nTotal: UGX {self.total}"
class AbekoApp(App):
    def build(self): return Shop()
AbekoApp().run()
