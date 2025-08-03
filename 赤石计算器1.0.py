# -*- coding: utf-8 -*-
from kivy.app           import App
from kivy.lang          import Builder
from kivy.clock         import Clock
from kivy.uix.boxlayout import BoxLayout
from kivy.properties    import StringProperty, NumericProperty
import re

KV = '''
<RootWidget>:
    orientation: 'vertical'
    canvas.before:
        Color:
            rgba: 1, 1, 1, 1
        Rectangle:
            pos: self.pos
            size: self.size

    BoxLayout:
        size_hint_y: .15
        Label:
            text: root.display_text
            font_size: '40sp'
            color: 0,0,0,1
            halign: 'right'
            valign: 'middle'
            text_size: self.width-20, self.height

    GridLayout:
        cols: 4
        spacing: 5
        padding: 5
        Button:
            text: '7'
            on_release: root.append('7')
        Button:
            text: '8'
            on_release: root.append('8')
        Button:
            text: '9'
            on_release: root.append('9')
        Button:
            text: '/'
            on_release: root.append('/')
        Button:
            text: '4'
            on_release: root.append('4')
        Button:
            text: '5'
            on_release: root.append('5')
        Button:
            text: '6'
            on_release: root.append('6')
        Button:
            text: '*'
            on_release: root.append('*')
        Button:
            text: '1'
            on_release: root.append('1')
        Button:
            text: '2'
            on_release: root.append('2')
        Button:
            text: '3'
            on_release: root.append('3')
        Button:
            text: '-'
            on_release: root.append('-')
        Button:
            text: '0'
            on_release: root.append('0')
        Button:
            text: '.'
            on_release: root.append('.')
        Button:
            text: 'C'
            on_release: root.clear()
        Button:
            text: '+'
            on_release: root.append('+')
    Button:
        text: '='
        size_hint_y: .12
        on_release: root.calculate()
    ProgressBar:
        max: 100
        value: root.progress
        size_hint_y: .05
'''

class RootWidget(BoxLayout):
    display_text = StringProperty('0')
    progress     = NumericProperty(0)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.expr = ''

    def append(self, ch):
        self.expr += str(ch)
        self.display_text = self.expr

    def clear(self):
        self.expr = ''
        self.display_text = '0'

    def calculate(self):
        if not self.expr:
            return
        if not re.fullmatch(r'[\d+\-*/.]+', self.expr):
            self.display_text = 'Error'
            self.expr = ''
            return

        nums = re.findall(r'\d+\.?\d*', self.expr)
        for n in map(float, nums):
            if n > 1e6:
                self.display_text = '算力不够'
                return

        self.progress = 0
        Clock.schedule_interval(self.update_progress, 0.05)

    def update_progress(self, dt):
        self.progress += 5
        if self.progress >= 100:
            Clock.unschedule(self.update_progress)
            self.finish_calc()
            return False

    def finish_calc(self):
        try:
            value = eval(self.expr) + 1  # 永远给错误结果
            self.display_text = str(value)
        except:
            self.display_text = 'Error'
        self.expr = ''
        self.progress = 0

class ChishiApp(App):
    def build(self):
        Builder.load_string(KV)
        return RootWidget()

if __name__ == '__main__':
    ChishiApp().run()