from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.boxlayout import BoxLayout
from kivy.core.window import Window
import random


Window.Clearcolor = (0.2, 0.9, 0.1, 1)

class WelcomeScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)

        self.name_input = TextInput(hint_text="Digite seu nome", multiline=False)
        self.continue_button = Button(text="Continuar", size_hint_y=None, height='48dp', background_color= (1, 0.5, 0.2, 1))
        self.continue_button.bind(on_release=self.go_to_suggestion)

        layout.add_widget(self.name_input)
        layout.add_widget(self.continue_button)

        self.add_widget(layout)

    def go_to_suggestion(self, instance):
        suggestion_screen = self.manager.get_screen('suggestion')
        suggestion_screen.welcome_user(self.name_input.text.strip() or "Visitante")
        self.manager.current = 'suggestion'


class SuggestionScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)

        self.welcome_label = Label(text="", size_hint_y=None, height='40dp')

        self.genre_spinner = Spinner(
            text="Selecione um gênero de filme",
            values=["Ação", "Comédia", "Animação"],
            size_hint_y=None, height='48dp'
        )

        self.suggest_button = Button(
            text="Sugerir Filme",
            size_hint_y=None, height='48dp',
            background_color= (1, 0.5, 0.2, 1)
        )
        self.suggest_button.bind(on_release=self.suggest_movie)

        self.movie_label = Label(text="", halign='center', valign='middle')

        layout.add_widget(self.welcome_label)
        layout.add_widget(self.genre_spinner)
        layout.add_widget(self.suggest_button)
        layout.add_widget(self.movie_label)

        self.add_widget(layout)

    def welcome_user(self, name):
        self.welcome_label.text = f"Bem-vindo, {name}!"

    def suggest_movie(self, instance):
        movies = {
            "Ação": ["Velozes e Furiosos 5", "Homem-Aranha: Sem Volta para Casa","Kick-Ass"],
            "Comédia": ["Meu Pai é um Perigo", "17 Outra Vez", "Gente Grande"],
            "Animação": ["Bee Movie", "Coraline", "A Casa Monstro"]
        }

        genre = self.genre_spinner.text
        if genre in movies:
            self.movie_label.text = random.choice(movies[genre])
        else:
            self.movie_label.text = "Por favor, selecione um gênero válido."


class MovieApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(WelcomeScreen(name='welcome'))
        sm.add_widget(SuggestionScreen(name='suggestion'))
        return sm


if __name__ == '__main__':
    MovieApp().run()
