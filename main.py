from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button

def agent_respond(message):
    m = message.lower()
    if m == "пока":
        return "Пока! Заходи ещё."
    if m == "привет":
        return "Привет. Чем займёмся?"
    if m == "как дела":
        return "Нормально. А у тебя?"
    return f"«{message}» — принято. Расскажешь, что с этим делать?"

class DonikApp(App):
    def build(self):
        self.title = "DONIK"
        layout = BoxLayout(orientation="vertical", padding=10, spacing=10)
        self.chat = Label(text="=== DONIK ===\nНапиши сообщение.", halign="left", valign="top")
        self.chat.bind(size=lambda i, s: setattr(self.chat, "text_size", s))
        self.input = TextInput(size_hint_y=None, height=44, multiline=False)
        btn = Button(text="Отправить", size_hint_y=None, height=44)
        btn.bind(on_press=self.on_send)
        layout.add_widget(self.chat)
        layout.add_widget(self.input)
        layout.add_widget(btn)
        return layout

    def on_send(self, instance):
        user = self.input.text.strip()
        if not user:
            return
        self.chat.text += f"\n\nТы: {user}\nDONIK: {agent_respond(user)}"
        self.input.text = ""

DonikApp().run()
