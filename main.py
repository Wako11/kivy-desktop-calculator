from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput

Window.size = (300,600)

class CalculatorApp(App):

    def build(self):
        #Main vertical container
        main_layout = BoxLayout(orientation="vertical", padding=10, spacing=10)

        #Calculator display screen

        self.display = TextInput(
            multiline=False,
            readonly=True,
            halign="right",
            font_size=40,
            foreground_color=(0,0,0,1),
            background_color=(1,1,1,1),
            size_hint=(1, 0.25)
        )
        main_layout.add_widget(self.display)

        # 4x4 Grid for Buttons
        buttons_grid = GridLayout(cols=4, spacing=10)

        buttons = [
            "7",
            "8",
            "9",
            "/",
            "4",
            "5",
            "6",
            "*",
            "1",
            "2",
            "3",
            "-",
            "C",
            "0",
            "=",
            "*",
        ]

        for label in buttons:

            button = Button(text=label, font_size=28)
            button.bind(on_press=self.on_button_press)
            buttons_grid.add_widget(button)

        main_layout.add_widget(buttons_grid)

        return main_layout

    #Functionality of Buttons

    def on_button_press(self, instance):
      
        button_text = instance.text.strip().upper()

        if button_text.upper() == "C":
            # Clear display
            self.display.text == ""
            return
        
        if button_text =="=":
            #Evaluate the math expression safely
            try:
                self.display.text = str(eval(self.display.text))
            except Exception:
                self.display.text == "Error"
            return
            # Reset if "Error" is currently shown, otherwise append text

        if self.display.text == "Error":
            self.display.text = button_text
        else:
            self.display.text += button_text


if __name__=="__main__":
    CalculatorApp().run()
