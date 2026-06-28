from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.core.window import Window
from kivy.core.audio import SoundLoader
from kivy.animation import Animation
from kivy.clock import Clock


# ---------------- WINDOW SETTINGS ---------------- #

Window.clearcolor = (0, 0, 0, 1)


# ---------------- INTRO SCREEN ---------------- #

class IntroScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = FloatLayout()

        # Background Image
        bg = Image(
            source='assets/images/background.jpg',
            allow_stretch=True,
            keep_ratio=False
        )

        # Title
        title = Label(
            text="Memory Realm ❤️",
            font_size=48,
            font_name='assets/fonts/Poppins-Regular.ttf',
            pos_hint={"center_x": 0.5, "center_y": 0.78},
            color=(1, 1, 1, 1)
        )
        title.opacity=0

        # Subtitle
        subtitle = Label(
            text="A universe made for us...",
            font_size=22,
            font_name='assets/fonts/Poppins-Regular.ttf',
            pos_hint={"center_x": 0.5, "center_y": 0.68},
            color=(0.9, 0.9, 1, 1)
        )

        # Enter Button
        enter_button = Button(
            text="Enter",
            size_hint=(0.4, 0.1),
            pos_hint={"center_x": 0.5, "center_y": 0.35},
            font_size=26,
            font_name='assets/fonts/Poppins-Regular.ttf',
            background_color=(0.4, 0.2, 0.7, 0.9),
            color=(1, 1, 1, 1)
        )

        enter_button.bind(on_press=self.go_to_menu)

        # Add Widgets
        layout.add_widget(bg)
        layout.add_widget(title)
        Animation(opacity=1, duration=2).start(title)
        layout.add_widget(subtitle)
        layout.add_widget(enter_button)
        enter_button.opacity=0

        Animation(
            opacity=1,
            duration=2,
        ).start(enter_button)

        self.add_widget(layout)

    # Screen Transition
    def go_to_menu(self, instance):
        self.manager.current = "menu"


# ---------------- MENU SCREEN ---------------- #

class MenuScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
    
        layout = FloatLayout()
        
        # Background
        bg = Image(
            source='assets/images/background.jpg',
            allow_stretch=True,
            keep_ratio=False
        )

        # Title
        title = Label(
            text="Main Realm",
            font_size=42,
            font_name='assets/fonts/Poppins-Regular.ttf',
            pos_hint={"center_x": 0.5, "center_y": 0.85},
            color=(1, 1, 1, 1)
        )

        # Memories Button
        memories_btn = Button(
            text="Memories",
            size_hint=(0.5, 0.1),
            pos_hint={"center_x": 0.5, "center_y": 0.62},
            font_size=24,
            font_name='assets/fonts/Poppins-Regular.ttf',
            background_color=(0.3, 0.2, 0.6, 0.9)
        )

        memories_btn.bind(on_press=self.go_to_memories)
        
        def animate_button(self, instance):

            anim = Animation(
                background_color=(0.6, 0.3, 1, 1),
                duration=0.2
            ) + Animation(
                background_color=(0.3, 0.2, 0.6, 0.9),
                duration=0.2
            )
            anim.start(instance)

        # Letters Button
        letters_btn = Button(
            text="Letters",
            size_hint=(0.5, 0.1),
            pos_hint={"center_x": 0.5, "center_y": 0.47},
            font_size=24,
            font_name='assets/fonts/Poppins-Regular.ttf',
            background_color=(0.3, 0.2, 0.6, 0.9)
        )
        letters_btn.bind(on_press=self.go_to_letters)

        # Music Button
        music_btn = Button(
            text="Music",
            size_hint=(0.5, 0.1),
            pos_hint={"center_x": 0.5, "center_y": 0.32},
            font_size=24,
            font_name='assets/fonts/Poppins-Regular.ttf',
            background_color=(0.3, 0.2, 0.6, 0.9)
        )
        music_btn.bind(on_press=self.go_to_music)

        quiz_btn = Button(
            text="Quiz Challenge ❤️",
            size_hint=(0.5, 0.1),
            pos_hint={"center_x": 0.5, "center_y": 0.02},
            font_size=24,
            font_name='assets/fonts/Poppins-Regular.ttf',
            background_color=(0.7, 0.2, 0.5, 0.9)
            )

        quiz_btn.bind(on_press=self.go_to_quiz)
        
        # Add Widgets
        layout.add_widget(bg)
        layout.add_widget(title)
        layout.add_widget(memories_btn)
        layout.add_widget(letters_btn)
        layout.add_widget(music_btn)
        layout.add_widget(quiz_btn)

        self.add_widget(layout)

    # Go To Memories Screen
    def go_to_memories(self, instance):
        self.manager.current = "memories"

    def go_to_letters(self, instance):
        self.manager.current = "letters"

    def go_to_music(self, instance):
        self.manager.current = "music"
    
    def go_to_quiz(self, instance):
        self.manager.current = "quiz"

# ---------------- MEMORIES SCREEN ---------------- #

class MemoriesScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        root = FloatLayout()

        # Background
        bg = Image(
            source='assets/images/background.jpg',
            allow_stretch=True,
            keep_ratio=False
        )

        # Scroll View
        scroll = ScrollView(
            size_hint=(1, 1)
        )

        # Main Content
        content = GridLayout(
            cols=1,
            spacing=30,
            padding=30,
            size_hint_y=None,
            size_hint_x=1
        )

        content.bind(minimum_height=content.setter('height'))

        # ---------------- MEMORY CARD 1 ---------------- #

        card1 = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=500,
            spacing=15,
            padding=15
        )

        img1 = Image(
            source='assets/images/memory1.jpg'
        )

        title1 = Label(
            text='Our First Memory ❤️',
            font_size=28,
            font_name='assets/fonts/Poppins-Regular.ttf',
            size_hint_y=None,
            height=50,
            color=(1, 1, 1, 1)
        )

        text1 = Label(
            text='Bas Meri shakal par yeh sticker lga hua hai yaar...',
            font_size=18,
            font_name='assets/fonts/Poppins-Regular.ttf',
            color=(1, 1, 1, 1)
        )

        card1.add_widget(img1)
        card1.add_widget(title1)
        card1.add_widget(text1)
        card1.opacity=0

        Animation(
            opacity=1,
            duration=2,
        ).start(card1)

        # ---------------- MEMORY CARD 2 ---------------- #

        card2 = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=500,
            spacing=15,
            padding=15
        )

        img2 = Image(
            source='assets/images/memory2.jpg'
        )

        title2 = Label(
            text='A Beautiful Day 🌌',
            font_size=28,
            font_name='assets/fonts/Poppins-Regular.ttf',
            size_hint_y=None,
            height=50,
            color=(1, 1, 1, 1)
        )

        text2 = Label(
            text='Every moment with you became part of this universe...',
            font_size=18,
            font_name='assets/fonts/Poppins-Regular.ttf',
            color=(1, 1, 1, 1)
        )

        card2.add_widget(img2)
        card2.add_widget(title2)
        card2.add_widget(text2)
        card2.opacity=0

        Animation(
            opacity=1,
            duration=2,
        ).start(card2)

        # Add Cards
        content.add_widget(card1)
        content.add_widget(card2)

        # Important
        content.height = 1200

        scroll.add_widget(content)

        # Back Button
        back_btn = Button(
            text="Back",
            size_hint=(0.2, 0.08),
            pos_hint={"x": 0.03, "top": 0.98},
            font_size=20
        )

        back_btn.bind(on_press=self.go_back)

        # Add Widgets
        root.add_widget(bg)
        root.add_widget(scroll)
        root.add_widget(back_btn)

        self.add_widget(root)

    # Go Back To Menu
    def go_back(self, instance):
        self.manager.current = "menu"

# ---------------- LETTERS SCREEN ---------------- #

class LettersScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.full_text = (
            "Every memory with you became part of the universe "
            "I never want to leave. This app is not just code... "
            "it is a collection of emotions, memories,and moments "
            "which we had lived together and we want to live till "
            "our death. These moments mattered to me the most My Love. 😌💞"
        )

        self.current_index = 0

        root = FloatLayout()

        # Background
        bg = Image(
            source='assets/images/background.jpg',
            allow_stretch=True,
            keep_ratio=False
        )

        # Title
        title = Label(
            text="Letters ❤️",
            font_size=40,
            font_name='assets/fonts/Poppins-Regular.ttf',
            pos_hint={"center_x": 0.5, "center_y": 0.9},
            color=(1, 1, 1, 1)
        )

        # Letter Text
        self.letter_label = Label(
            text="",
            font_size=22,
            font_name='assets/fonts/Poppins-Regular.ttf',
            size_hint=(0.8, 0.5),
            pos_hint={"center_x": 0.5, "center_y": 0.5},
            color=(1, 1, 1, 1),
            halign='center',
            valign='middle'
        )

        self.letter_label.bind(size=self.update_text_width)

        # Back Button
        back_btn = Button(
            text="Back",
            size_hint=(0.2, 0.08),
            pos_hint={"x": 0.03, "top": 0.98},
            font_size=20
        )

        back_btn.bind(on_press=self.go_back)

        # Add Widgets
        root.add_widget(bg)
        root.add_widget(title)
        root.add_widget(self.letter_label)
        root.add_widget(back_btn)

        self.add_widget(root)

    def on_enter(self):

        self.current_index = 0
        self.letter_label.text = ""

        Clock.schedule_interval(self.type_letter, 0.05)

    def type_letter(self, dt):

        if self.current_index < len(self.full_text):

            self.letter_label.text += self.full_text[self.current_index]
            self.current_index += 1

        else:
            return False

    def update_text_width(self, *args):
        self.letter_label.text_size = self.letter_label.size

    def go_back(self, instance):
        self.manager.current = "menu"

# ---------------- MUSIC SCREEN ---------------- #

class MusicScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        root = FloatLayout()

        # Background
        bg = Image(
            source='assets/images/background.jpg',
            allow_stretch=True,
            keep_ratio=False
        )

        # Title
        title = Label(
            text="Music Chamber 🎵",
            font_size=40,
            font_name='assets/fonts/Poppins-Regular.ttf',
            pos_hint={"center_x": 0.5, "center_y": 0.9},
            color=(1, 1, 1, 1)
        )

        # Album Art
        album = Image(
            source='assets/images/album.jpg',
            size_hint=(0.6, 0.4),
            pos_hint={"center_x": 0.5, "center_y": 0.62}
        )

        # Play Button
        play_btn = Button(
            text="Play",
            size_hint=(0.25, 0.1),
            pos_hint={"center_x": 0.35, "center_y": 0.25},
            font_size=22,
            background_color=(0.3, 0.7, 0.4, 0.9)
        )

        # Pause Button
        pause_btn = Button(
            text="Pause",
            size_hint=(0.25, 0.1),
            pos_hint={"center_x": 0.65, "center_y": 0.25},
            font_size=22,
            background_color=(0.7, 0.3, 0.3, 0.9)
        )

        # Back Button
        back_btn = Button(
            text="Back",
            size_hint=(0.2, 0.08),
            pos_hint={"x": 0.03, "top": 0.98},
            font_size=20
        )

        # Load Song
        self.song = SoundLoader.load('assets/music/song1.mp3')

        # Button Functions
        play_btn.bind(on_press=self.play_music)
        pause_btn.bind(on_press=self.pause_music)
        back_btn.bind(on_press=self.go_back)

        # Add Widgets
        root.add_widget(bg)
        root.add_widget(title)
        root.add_widget(album)
        root.add_widget(play_btn)
        root.add_widget(pause_btn)
        root.add_widget(back_btn)

        self.add_widget(root)

    # Play Music

    def play_music(self, instance):

        app = App.get_running_app()

    # Stop background music
        if app.bg_music:
            app.bg_music.stop()

    # Play song
        if self.song:
            self.song.play()

    # Pause Music
    def pause_music(self, instance):

        if self.song:
            self.song.stop()

    # Back To Menu
    def go_back(self, instance):

        app = App.get_running_app()

    # Stop song
        if self.song:
            self.song.stop()

    # Restart background theme
        if app.bg_music:
            app.bg_music.play()

        self.manager.current = "menu"

        self.manager.current = "menu"

# ---------------- QUIZ ---------------- #

QUESTIONS = [
        {
            "question": "Which one of the following was the most memorable day in our entire life?",
            "options": [
                "1st January",
                "3rd July",
                "24th October",
                "14th November"
            ],
            "answer": 0
        },

        {
            "question": "When was the first time we both got time to spend with each other?",
            "options": [
                "27th January",
                "14th November",
                "14th February",
                "13th January"
            ],
            "answer": 0
        },

        {
            "question": "How many times have we celebrated Valentine's Day till today?",
            "options": [
                "1 time",
                "2 times",
                "3 times",
                "0 times"
            ],
            "answer": 2
        },

        {
            "question": "Who is my most favourite person in my entire life?",
            "options": [
                "My best friend",
                "My family",
                "You ❤️",
                "My hobbies"
            ],
            "answer": 2
        },

        {
            "question": "Why are you so important to me?",
            "options": [
                "Because I love you",
                "Because you proved yourself",
                "Because you hold a special position in my life",
                "All of the above"
            ],
            "answer": 3
        }
    ]

# --------------- QUIZ SCREEN --------------- #

class QuizScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.question_index = 0
        self.score = 0

        root = FloatLayout()

        # Background
        bg = Image(
            source='assets/images/background.jpg',
            allow_stretch=True,
            keep_ratio=False
        )

        # Question Label
        self.question_label = Label(
            text="",
            font_size=24,
            size_hint=(0.9, 0.2),
            pos_hint={"center_x": 0.5, "center_y": 0.8},
            color=(1, 1, 1, 1)
        )

        root.add_widget(bg)
        root.add_widget(self.question_label)

        self.progress_label = Label(
            text="Question 1/5",
            font_size=18,
            size_hint=(0.3, 0.5),
            pos_hint={"right": 0.98, 'top': 0.98},
            color=(1, 1, 1, 1)
        )

        root.add_widget(self.progress_label)

        # Answer Buttons
        self.answer_buttons = []

        for i in range(4):

            btn = Button(
                text="",
                size_hint=(0.7, 0.1),
                pos_hint={
                    "center_x": 0.5,
                    "center_y": 0.55 - (i * 0.12)
                },
                font_size=18
            )

            btn.bind(on_press=self.check_answer)

            self.answer_buttons.append(btn)
            root.add_widget(btn)

        self.add_widget(root)

        self.load_question()

    def load_question(self):

        question_data = QUESTIONS[self.question_index]

        self.question_label.text = question_data["question"]

        self.progress_label.text = ( f"Question {self.question_index + 1} / {len (QUESTIONS) }")

        for i in range(4):
            self.answer_buttons[i].text = question_data["options"][i]

    def check_answer(self, instance):
        
        correct_sound=SoundLoader.load("assets/sfx/correct.mp3")

        wrong_sound=SoundLoader.load("assets/sfx/wrong.mp3")
        
        question_data = QUESTIONS[self.question_index]

        selected_index = self.answer_buttons.index(instance)

        correct_index = question_data["answer"]

        if selected_index == correct_index:

            self.score += 1

            instance.background_color = (0, 1, 0, 1)

        else:

            instance.background_color = (1, 0, 0, 1)

            self.answer_buttons[correct_index].background_color = (
                0, 1, 0, 1
        )
        
        
        
        Clock.schedule_once(
            lambda dt: self.next_question(),
            1

        
    )

    def next_question(self):

        for btn in self.answer_buttons:

            btn.background_color = (1, 1, 1, 1)

        self.question_index += 1

        if self.question_index < len(QUESTIONS):

            self.load_question()

        else:

            self.show_result()

    def show_result(self):

        self.clear_widgets()

        layout = FloatLayout()

        result_label = Label(
            text=f"You Scored {self.score}/5 🤍",
            font_size=40,
            pos_hint={"center_x": 0.5, "center_y": 0.65},
            color=(1, 1, 1, 1)
            )

        layout.add_widget(result_label)

        if self.score == 5:

            message = Label(
                text=(
                    "Perfect Score ❤️\n\n"
                    "You know our story better than anyone.\n\n"
                    "A hidden memory has been unlocked."
                    ),

                    font_size=24,
                    pos_hint={"center_x": 0.5, "center_y": 0.45},
                    color=(1, 1, 1, 1)
                )

            unlock_btn = Button(
                text="Open Secret Memory ❤️",
                size_hint=(0.5, 0.1),
                pos_hint={"center_x": 0.5, "center_y": 0.25}
            )

            unlock_btn.bind(on_press=self.open_secret)

            layout.add_widget(message)
            layout.add_widget(unlock_btn)

        if self.score >= 3:

            result_text = (
                        "Very Good ❤️\n\n"
                        "You know our memories quite well.\n\n"
                        "Try once more for the secret memory."
            )

        else:

            result_text = (
                        "Nice Try ❤️\n\n"
                        "Some memories may need refreshing.\n\n"
                        "Give it another shot."
            )

            message = Label(
                text=result_text,
                ont_size=24,
                pos_hint={"center_x": 0.5, "center_y": 0.45},
                color=(1, 1, 1, 1)
                )

            retry_btn = Button(
                text="Retry Quiz",
                size_hint=(0.4, 0.1),
                pos_hint={"center_x": 0.5, "center_y": 0.25}
            )

            retry_btn.bind(on_press=self.retry_quiz)

            layout.add_widget(message)
            layout.add_widget(retry_btn)

        self.add_widget(layout)

    def retry_quiz(self, instance):

        self.question_index = 0
        self.score = 0

        self.manager.current = "menu"

    def open_secret(self, instance):

        self.manager.current = "secret"

# ---------------- SECRETMEMORYSCREEN ---------------- #

class SecretMemoryScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        root = FloatLayout()

        # Background
        bg = Image(
            source='assets/images/background.jpg',
            allow_stretch=True,
            keep_ratio=False
        )

        # Title
        title = Label(
            text="Secret Memory ❤️",
            font_size=42,
            font_name='assets/fonts/Poppins-Regular.ttf',
            pos_hint={"center_x": 0.5, "center_y": 0.92},
            color=(1, 1, 1, 1)
        )

        # Secret Image
        memory_image = Image(
            source='assets/images/secret_memory.png',
            size_hint=(0.7, 0.4),
            pos_hint={"center_x": 0.5, "center_y": 0.65}
        )

        # Message
        message = Label(
            text=(
                "Do you remember this place\n"
                "where we had spent our first time.\n\n"
                "This place is very memorable for us.\n\n"
                "Thank you for every moment,\n"
                "every laugh, every conversation,\n"
                "and every memory we've created together till this day. 💝"
            ),
            font_size=20,
            size_hint=(0.85, 0.25),
            pos_hint={"center_x": 0.5, "center_y": 0.35},
            color=(1, 1, 1, 1)
        )

        # Finale Button
        finale_btn = Button(
            text="One Last Thing... 😌",
            size_hint=(0.5, 0.1),
            pos_hint={"center_x": 0.5, "center_y": 0.12},
            font_size=22
        )

        finale_btn.bind(on_press=self.go_to_finale)

        root.add_widget(bg)
        root.add_widget(title)
        root.add_widget(memory_image)
        root.add_widget(message)
        root.add_widget(finale_btn)

        self.add_widget(root)

    def go_to_finale(self, instance):
        self.manager.current = "finale"

# ---------------- FINALESCREEN ---------------- #

class FinaleScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.slide_index = 0

        self.slides = [
            (
                "assets/images/slide1.jpg",
                "First memory of our most memorable place."
            ),

            (
                "assets/images/slide2.jpg",
                "Some moments become chapters."
            ),
        ]

        root = FloatLayout()

        self.image = Image(
            source=self.slides[0][0],
            allow_stretch=True,
            keep_ratio=False
        )

        self.caption = Label(
            text=self.slides[0][1],
            font_size=28,
            font_name='assets/fonts/Poppins-Regular.ttf',
            size_hint=(0.9, 0.2),
            pos_hint={"center_x": 0.5, "center_y": 0.15},
            color=(1, 1, 1, 1)
        )

        root.add_widget(self.image)
        root.add_widget(self.caption)

        self.add_widget(root)

    def on_enter(self):

        self.slide_index = 0

        self.image.source = self.slides[0][0]
        self.caption.text = self.slides[0][1]

        Clock.schedule_interval(self.next_slide, 4)

    def next_slide(self, dt):

        self.slide_index += 1

        if self.slide_index < len(self.slides):

            self.image.opacity = 0

            self.image.source = self.slides[self.slide_index][0]
            self.caption.text = self.slides[self.slide_index][1]

            Animation(
                opacity=1,
                duration=1
            ).start(self.image)

        else:

            Clock.unschedule(self.next_slide)

            self.show_birthday_reveal()

            return False

    def show_birthday_reveal(self):

        self.clear_widgets()
        
        app = App.get_running_app()

        
        if hasattr(app, "bg_music") and app.bg_music:
            app.bg_music.stop()

        self.finale_music = SoundLoader.load(
            "assets/music/finale.mp3"
        )

        if self.finale_music:
            self.finale_music.play()
        
        root = FloatLayout()

        bg = Image(
            source='assets/images/background.jpg',
            allow_stretch=True,
            keep_ratio=False
        )

        title = Label(
            text="🎂 HAPPY BIRTHDAY MY DEAR 🎂",
            font_size=50,
            font_name='assets/fonts/Poppins-Regular.ttf',
            pos_hint={"center_x": 0.5, "center_y": 0.8},
            color=(1, 1, 1, 1)
        )

        title.opacity = 0

        Animation(
            opacity=1,
            duration=2
        ).start(title)

        self.message = Label(
            text="",
            font_size=22,
            size_hint=(0.85, 0.4),
            pos_hint={"center_x": 0.5, "center_y": 0.45},
            color=(1, 1, 1, 1)
        )

        root.add_widget(bg)
        root.add_widget(title)
        root.add_widget(self.message)

        self.add_widget(root)

        self.final_text = (
            "Happy Birthday My Favourite Soul 💝\n\n"
            "This app was built line by line,\n"
            "screen by screen,\n"
            "memory by memory.\n\n"
            "Every photo,\n"
            "every message,\n"
            "every song.\n\n"
            "For one reason.\n\n"
            "You, Pretty Angel.😌💌"
        )

        self.char_index = 0

        Clock.schedule_interval(
            self.type_message,
            0.05
        )

    def type_message(self, dt):

        if self.char_index < len(self.final_text):

            self.message.text += self.final_text[self.char_index]

            self.char_index += 1

        else:

            self.show_completion_button()

            return False

    def show_completion_button(self):

        complete_btn = Button(
            text="Close Journey",
            size_hint=(0.4, 0.08),
            pos_hint={"center_x": 0.5, "center_y": 0.12},
            font_size=20
        )

        complete_btn.bind(
            on_press=self.show_certificate
        )
        self.children[0].add_widget(complete_btn)

    def show_certificate(self, instance):

        self.clear_widgets()

        root = FloatLayout()

        bg = Image(
            source="assets/images/background.jpg",
            allow_stretch=True,
            keep_ratio=False
        )
        
        certificate = Label(
            text=(
                "Memory Realm Completed ❤\n \n"
                "Created By: \n"
                "Aditya Raj\n\n"
                "Especially For: \n"
                "Cute Angel 💝 \n\n"
                "2026"
            ),
            font_size=30,
            size_hint=(0.9 , 0.6),
            pos_hint={"center_x": 0.5, "center_y": 0.5},
            color=(1, 1, 1, 1)
        )

        root.add_widget(bg)
        root.add_widget(certificate)

        self.add_widget(root)

# ---------------- MAIN APP ---------------- #

class MemoryRealmApp(App):

    def on_start(self):

        self.bg_music = SoundLoader.load(
        'assets/music/theme.mp3'
    )

        if  self.bg_music:
            self.bg_music.volume = 0.3
            self.bg_music.play()

    def build(self):

        sm = ScreenManager(
            transition=FadeTransition(duration=0.5)
        )

        sm.add_widget(IntroScreen(name="intro"))
        sm.add_widget(MenuScreen(name="menu"))
        sm.add_widget(MemoriesScreen(name="memories"))
        sm.add_widget(LettersScreen(name="letters"))
        sm.add_widget(MusicScreen(name="music"))
        sm.add_widget(QuizScreen(name="quiz"))
        sm.add_widget(SecretMemoryScreen(name="secret"))
        sm.add_widget(FinaleScreen(name="finale"))

        return sm


# ---------------- RUN APP ---------------- #

MemoryRealmApp().run()