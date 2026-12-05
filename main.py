"""
Calculator+ : scientific calculator, history, unit converter and BMI.
Single file, Kivy only (icons are drawn in code). Runs in Pydroid 3.
"""
import base64
import json
import math
import os
import random
import re
from datetime import datetime

from kivy.animation import Animation
from kivy.app import App
from kivy.clock import Clock
from kivy.core.text import Label as CoreLabel
from kivy.core.window import Window
from kivy.graphics import (Color, Ellipse, Line, Rectangle, RoundedRectangle,
                           Triangle)
from kivy.graphics.texture import Texture
from kivy.metrics import dp, sp
from kivy.properties import ListProperty, NumericProperty
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen, ScreenManager, SlideTransition
from kivy.uix.scrollview import ScrollView
from kivy.uix.spinner import Spinner, SpinnerOption
from kivy.uix.textinput import TextInput
from kivy.uix.widget import Widget
from kivy.utils import get_color_from_hex as hx

# ---------------------------------------------------------------- theme
BG_TOP, BG_BOTTOM = "#2D1B4E", "#0C0E1B"
CARD = hx("#1B1A30")
KEY = hx("#2C2B4A")
NUM = hx("#45436B")
FUNC = hx("#3A3664")
OP = hx("#4A42C8")
ACCENT = hx("#7C6CFF")
SHIFT = hx("#D9704A")
DANGER = hx("#B8336A")
ERROR = hx("#FF6B81")
TEXT = hx("#F4F4FA")
MUTED = hx("#9A9AB8")
CYAN = hx("#5EE6D0")
AMBER = hx("#FFC857")
DARK = hx("#10121F")


# ---------------------------------------------------------------- app icon
# 128x128 PNG stored as text, so the app stays a single file
ICON_B64 = (
    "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"
)


# ---------------------------------------------------------------- maths engine
class CalcError(Exception):
    pass


FUNCS = ("asinh", "acosh", "atanh", "asin", "acos", "atan", "sinh", "cosh",
         "tanh", "sin", "cos", "tan", "cbrt", "abs", "log", "ln", "√")
WORDS = FUNCS + ("root", "Ans", "π", "e", "M", "C", "P")
TOKEN_RE = re.compile(
    r"\s*((?:\d+(?:\.\d*)?|\.\d+)(?:E[+\-−]?\d+)?|"
    + "|".join(map(re.escape, sorted(WORDS, key=len, reverse=True)))
    + r"|[+\-−×÷*/^!%(),])")
TO_RADIANS = {"DEG": math.pi / 180, "RAD": 1.0, "GRAD": math.pi / 200}


def tokenize(text):
    tokens, pos, text = [], 0, text.strip()
    while pos < len(text):
        match = TOKEN_RE.match(text, pos)
        if not match:
            raise CalcError("Invalid input")
        tokens.append(match.group(1))
        pos = match.end()
    return tokens


def split_keys(text):
    """Turn an expression back into editable key presses."""
    out = []
    for tok in tokenize(text):
        if tok[0].isdigit() or tok[0] == ".":
            out.extend(tok)
        elif tok == "(" and out and out[-1] in FUNCS:
            out[-1] += "("
        else:
            out.append(tok)
    return out


class Parser:
    """Small safe expression parser (no eval)."""

    def __init__(self, text, angle="DEG", ans=0.0, mem=0.0):
        self.angle, self.ans, self.mem = angle, ans, mem
        self.tokens = tokenize(text)
        self.i = 0

    def peek(self):
        return self.tokens[self.i] if self.i < len(self.tokens) else None

    def take(self):
        tok = self.peek()
        self.i += 1
        return tok

    def parse(self):
        if not self.tokens:
            raise CalcError("Empty")
        value, _ = self.expr()
        if self.peek() is not None:
            raise CalcError("Syntax error")
        return value

    def expr(self):
        value, pct = self.term()
        while self.peek() in ("+", "-", "−"):
            op = self.take()
            rhs, rhs_pct = self.term()
            if rhs_pct:                 # 200 + 10%  ->  220
                rhs = value * rhs
            value = value + rhs if op == "+" else value - rhs
            pct = False
        return value, pct

    def term(self):
        value, pct = self.combo()
        while True:
            tok = self.peek()
            if tok in ("×", "*"):
                self.take()
                value *= self.combo()[0]
            elif tok in ("÷", "/"):
                self.take()
                divisor = self.combo()[0]
                if divisor == 0:
                    raise CalcError("Can't divide by zero")
                value /= divisor
            elif tok is not None and self.starts_atom(tok):
                value *= self.combo()[0]        # implicit: 2π, 3(4+1)
            else:
                return value, pct
            pct = False

    def combo(self):                            # nCr and nPr
        value, pct = self.unary()
        while self.peek() in ("C", "P"):
            op = self.take()
            n, r = value, self.unary()[0]
            if n != int(n) or r != int(r) or not 0 <= r <= n:
                raise CalcError("Needs whole numbers, r ≤ n")
            if n > 10000:
                raise CalcError("Too large")
            func = math.comb if op == "C" else math.perm
            value, pct = float(func(int(n), int(r))), False
        return value, pct

    @staticmethod
    def starts_atom(tok):
        return tok[0].isdigit() or tok[0] == "." or tok in FUNCS or tok in (
            "(", "π", "e", "Ans", "M")

    def unary(self):
        if self.peek() in ("-", "−"):
            self.take()
            value, pct = self.unary()
            return -value, pct
        if self.peek() == "+":
            self.take()
            return self.unary()
        return self.power()

    def power(self):
        value, pct = self.postfix()
        if self.peek() == "^":
            self.take()
            return math.pow(value, self.unary()[0]), False
        if self.peek() == "root":               # 3 root 8 = 2
            self.take()
            x = self.unary()[0]
            if x < 0:
                if value != int(value) or int(value) % 2 == 0:
                    raise CalcError("Math error")
                return -math.pow(-x, 1 / value), False
            return math.pow(x, 1 / value), False
        return value, pct

    def postfix(self):
        value, pct = self.atom(), False
        while self.peek() in ("!", "%"):
            if self.take() == "!":
                if value < 0:
                    raise CalcError("Math error")
                if value > 170:
                    raise CalcError("Too large")
                value, pct = math.gamma(value + 1), False
            else:
                value, pct = value / 100.0, True
        return value, pct

    def close_paren(self):
        if self.peek() == ")":
            self.take()
        elif self.peek() is not None:
            raise CalcError("Syntax error")
        # a missing ')' at the very end is allowed

    def atom(self):
        tok = self.take()
        if tok is None:
            raise CalcError("Incomplete")
        if tok[0].isdigit() or tok[0] == ".":
            return float(tok.replace("−", "-"))
        constants = {"π": math.pi, "e": math.e, "Ans": self.ans, "M": self.mem}
        if tok in constants:
            return constants[tok]
        if tok == "(":
            value = self.expr()[0]
            self.close_paren()
            return value
        if tok in FUNCS:
            if self.peek() != "(":
                return self.apply(tok, self.unary()[0])
            self.take()
            arg = self.expr()[0]
            if tok == "log" and self.peek() == ",":     # log(base, x)
                self.take()
                x = self.expr()[0]
                self.close_paren()
                if arg == 1:
                    raise CalcError("Math error")
                return math.log(x, arg)
            self.close_paren()
            return self.apply(tok, arg)
        raise CalcError("Syntax error")

    def apply(self, name, x):
        k = TO_RADIANS[self.angle]
        if name in ("sin", "cos", "tan"):
            r = x * k
            if name == "tan" and abs(math.cos(r)) < 1e-12:
                raise CalcError("Undefined")
            v = getattr(math, name)(r)
            return 0.0 if abs(v) < 1e-12 else v
        if name in ("asin", "acos", "atan"):
            return getattr(math, name)(x) / k
        if name == "√":
            return math.sqrt(x)
        if name == "cbrt":
            return math.copysign(abs(x) ** (1.0 / 3.0), x)
        if name == "abs":
            return abs(x)
        if name == "ln":
            return math.log(x)
        if name == "log":
            return math.log10(x)
        return getattr(math, name)(x)           # hyperbolic


def evaluate(text, angle="DEG", ans=0.0, mem=0.0):
    try:
        value = Parser(text, angle, ans, mem).parse()
    except ZeroDivisionError:
        raise CalcError("Can't divide by zero")
    except OverflowError:
        raise CalcError("Too large")
    except (ValueError, TypeError, RecursionError):
        raise CalcError("Math error")
    if not math.isfinite(value):
        raise CalcError("Too large")
    return value


def fmt(x):
    if x == 0:
        return "0"
    return "{:.12g}".format(x).replace("e", "E").replace("-", "−")


def pretty(text):
    return text.replace("root", " root ")


# ---------------------------------------------------------------- unit data
UNITS = {
    "Length": {"mm": 0.001, "cm": 0.01, "m": 1, "km": 1000, "inch": 0.0254,
               "foot": 0.3048, "yard": 0.9144, "mile": 1609.344},
    "Area": {"cm²": 1e-4, "m²": 1, "km²": 1e6, "ft²": 0.09290304,
             "yd²": 0.83612736, "acre": 4046.8564224, "hectare": 10000},
    "Volume": {"mL": 0.001, "L": 1, "m³": 1000, "tsp": 0.00492892159375,
               "tbsp": 0.01478676478125, "cup": 0.2365882365,
               "gallon (US)": 3.785411784},
    "Mass": {"mg": 1e-6, "g": 0.001, "kg": 1, "tonne": 1000,
             "ounce": 0.028349523125, "pound": 0.45359237},
    "Time": {"second": 1, "minute": 60, "hour": 3600, "day": 86400,
             "week": 604800},
    "Speed": {"m/s": 1, "km/h": 1 / 3.6, "mph": 0.44704, "knot": 1852 / 3600},
    "Temperature": {"Celsius": None, "Fahrenheit": None, "Kelvin": None},
    "Density": {"kg/m³": 1, "g/cm³": 1000, "kg/L": 1000, "lb/ft³": 16.018463374},
    "Energy": {"J": 1, "kJ": 1000, "cal": 4.184, "kcal": 4184, "Wh": 3600,
               "kWh": 3.6e6, "BTU": 1055.05585262},
    "Angle": {"degree": math.pi / 180, "radian": 1, "gradian": math.pi / 200,
              "arcminute": math.pi / 10800, "turn": 2 * math.pi},
    "Fuel": {"km/L": 1, "L/100km": None,
             "mpg (US)": 1.609344 / 3.785411784,
             "mpg (UK)": 1.609344 / 4.54609},
    "Data": {"bit": 0.125, "byte": 1, "KB": 1024, "MB": 1024 ** 2,
             "GB": 1024 ** 3, "TB": 1024 ** 4},
}
DEFAULTS = {
    "Length": ("m", "foot"), "Area": ("m²", "ft²"),
    "Volume": ("L", "gallon (US)"), "Mass": ("kg", "pound"),
    "Time": ("hour", "minute"), "Speed": ("km/h", "mph"),
    "Temperature": ("Celsius", "Fahrenheit"), "Density": ("g/cm³", "kg/m³"),
    "Energy": ("kcal", "kJ"), "Angle": ("degree", "radian"),
    "Fuel": ("km/L", "L/100km"), "Data": ("GB", "MB")}


def convert(category, value, src, dst):
    if src == dst:
        return value
    if category == "Temperature":
        c = {"Celsius": value, "Fahrenheit": (value - 32) * 5 / 9,
             "Kelvin": value - 273.15}[src]
        return {"Celsius": c, "Fahrenheit": c * 9 / 5 + 32,
                "Kelvin": c + 273.15}[dst]
    table = UNITS[category]
    if category == "Fuel":                      # L/100km is a reciprocal
        base = 100 / value if src == "L/100km" else value * table[src]
        return 100 / base if dst == "L/100km" else base / table[dst]
    return value * table[src] / table[dst]


def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight", hx("#4EA8FF")
    if bmi < 25:
        return "Normal", hx("#43D17C")
    if bmi < 30:
        return "Overweight", hx("#FFB547")
    return "Obese", ERROR


ADVICE = {
    "Underweight": [
        "See a doctor to check for an underlying cause.",
        "Eat regular, balanced meals with protein, whole grains and healthy "
        "fats.",
        "Strength exercises can help you build muscle."],
    "Normal": [
        "Keep eating a balanced diet with fruit and vegetables.",
        "Stay active on most days of the week.",
        "Sleep well and keep up regular health check-ups."],
    "Overweight": [
        "Favour vegetables, fruit and whole grains over sugary foods and "
        "drinks.",
        "Build in regular activity, such as brisk walking.",
        "Small changes you can keep up work best. A doctor can help."],
    "Obese": [
        "Book a check-up. A doctor can check blood pressure and blood sugar.",
        "Start with gentle activity and build up gradually.",
        "A doctor or dietitian can make a plan that suits you."],
}


# ---------------------------------------------------------------- icons
def draw_icon(name, x, y, s):
    """Draw a simple icon centred on (x, y); call inside a canvas block."""
    w = dp(1.3)

    def line(*points):
        Line(points=list(points), width=w, joint="round", cap="round")

    if name == "left":
        Triangle(points=[x - s, y, x + s * .7, y + s, x + s * .7, y - s])
    elif name == "right":
        Triangle(points=[x + s, y, x - s * .7, y + s, x - s * .7, y - s])
    elif name == "up":
        Triangle(points=[x, y + s * .8, x - s, y - s * .7, x + s, y - s * .7])
    elif name == "down":
        Triangle(points=[x, y - s * .8, x - s, y + s * .7, x + s, y + s * .7])
    elif name == "Length":
        Line(rounded_rectangle=(x - s, y - s * .45, 2 * s, s * .9, dp(3)),
             width=w)
        for i in range(1, 6):
            tx = x - s + i * s / 3
            line(tx, y + s * .45, tx, y + s * (.05 if i % 2 else -.1))
    elif name == "Area":
        Line(rectangle=(x - s * .75, y - s * .75, s * 1.5, s * 1.5), width=w)
        line(x - s * .75, y - s * .75, x + s * .75, y + s * .75)
        for dx in (-.75, .75):
            for dy in (-.75, .75):
                Rectangle(pos=(x + s * dx - dp(3), y + s * dy - dp(3)),
                          size=(dp(6), dp(6)))
    elif name == "Volume":
        Line(rectangle=(x - s * .85, y - s * .85, s * 1.25, s * 1.25), width=w)
        line(x - s * .85, y + s * .4, x - s * .35, y + s * .85,
             x + s * .85, y + s * .85, x + s * .4, y + s * .4)
        line(x + s * .85, y + s * .85, x + s * .85, y - s * .4,
             x + s * .4, y - s * .85)
    elif name == "Mass":
        line(x, y - s * .8, x, y + s * .8)
        line(x - s * .7, y + s * .55, x + s * .7, y + s * .55)
        line(x - s * .45, y - s * .8, x + s * .45, y - s * .8)
        for px in (x - s * .7, x + s * .7):
            line(px, y + s * .55, px - s * .3, y - s * .1,
                 px + s * .3, y - s * .1, px, y + s * .55)
    elif name == "Time":
        Line(circle=(x, y, s * .9), width=w)
        line(x, y + s * .5, x, y, x + s * .4, y)
    elif name == "Speed":
        Line(circle=(x, y - s * .35, s, -90, 90), width=w)
        line(x - s, y - s * .35, x + s, y - s * .35)
        line(x, y - s * .35, x + s * .45, y + s * .25)
        Ellipse(pos=(x - dp(3), y - s * .35 - dp(3)), size=(dp(6), dp(6)))
    elif name == "Temperature":
        Line(rounded_rectangle=(x - s * .22, y - s * .4, s * .44, s * 1.4,
                                s * .22), width=w)
        Ellipse(pos=(x - s * .42, y - s), size=(s * .84, s * .84))
        line(x, y - s * .4, x, y + s * .45)
    elif name == "Density":
        Ellipse(pos=(x - s * .65, y - s), size=(s * 1.3, s * 1.3))
        Triangle(points=[x, y + s, x - s * .6, y - s * .12,
                         x + s * .6, y - s * .12])
    elif name == "Energy":
        Triangle(points=[x + s * .3, y + s, x - s * .55, y - s * .1,
                         x + s * .1, y - s * .1])
        Triangle(points=[x - s * .3, y - s, x + s * .55, y + s * .1,
                         x - s * .1, y + s * .1])
    elif name == "Angle":
        line(x + s, y - s * .7, x - s * .9, y - s * .7,
             x + s * .6, y + s * .8)
        Line(circle=(x - s * .9, y - s * .7, s * .85, 45, 90), width=w)
    elif name == "Fuel":
        Line(rounded_rectangle=(x - s * .75, y - s * .85, s * 1.05, s * 1.7,
                                dp(3)), width=w)
        Rectangle(pos=(x - s * .52, y + s * .15), size=(s * .6, s * .45))
        line(x - s * .95, y - s * .85, x + s * .5, y - s * .85)
        line(x + s * .3, y, x + s * .55, y, x + s * .55, y - s * .5,
             x + s * .85, y - s * .5, x + s * .85, y + s * .4,
             x + s * .55, y + s * .7)
    elif name == "Data":
        Line(rounded_rectangle=(x - s * .6, y - s * .6, s * 1.2, s * 1.2,
                                dp(3)), width=w)
        Rectangle(pos=(x - s * .22, y - s * .22), size=(s * .44, s * .44))
        for t in (-.3, .3):
            line(x + s * t, y + s * .6, x + s * t, y + s * .95)
            line(x + s * t, y - s * .6, x + s * t, y - s * .95)
            line(x + s * .6, y + s * t, x + s * .95, y + s * t)
            line(x - s * .6, y + s * t, x - s * .95, y + s * t)
    elif name == "Male":
        Line(circle=(x - s * .2, y - s * .2, s * .6), width=w)
        line(x + s * .22, y + s * .22, x + s * .85, y + s * .85)
        line(x + s * .35, y + s * .85, x + s * .85, y + s * .85,
             x + s * .85, y + s * .35)
    elif name == "Female":
        Line(circle=(x, y + s * .35, s * .55), width=w)
        line(x, y - s * .2, x, y - s)
        line(x - s * .38, y - s * .6, x + s * .38, y - s * .6)


# ---------------------------------------------------------------- widgets
class Card(BoxLayout):
    def __init__(self, color=CARD, radius=18, **kw):
        super().__init__(**kw)
        with self.canvas.before:
            Color(rgba=color)
            self.rect = RoundedRectangle(radius=[dp(radius)])
        self.bind(pos=self._sync, size=self._sync)

    def _sync(self, *_):
        self.rect.pos, self.rect.size = self.pos, self.size


class Btn(ButtonBehavior, Label):
    """Rounded button with a press-flash animation."""
    bg = ListProperty([0, 0, 0, 1])

    def __init__(self, base=KEY, radius=14, on_tap=None, **kw):
        kw.setdefault("color", TEXT)
        kw.setdefault("font_size", sp(18))
        kw.setdefault("halign", "center")
        kw.setdefault("valign", "middle")
        kw.setdefault("markup", True)
        super().__init__(**kw)
        self.base = list(base)
        self.bg = list(base)
        self.on_tap = on_tap
        with self.canvas.before:
            self._color = Color(rgba=self.bg)
            self._rect = RoundedRectangle(radius=[dp(radius)])
        self.bind(pos=self._sync, size=self._sync, bg=self._paint)

    def _sync(self, *_):
        self._rect.pos, self._rect.size = self.pos, self.size
        self.text_size = self.size

    def _paint(self, *_):
        self._color.rgba = self.bg

    def set_base(self, color):
        Animation.cancel_all(self, "bg")
        self.base = list(color)
        self.bg = list(color)

    def on_state(self, _, state):
        if not hasattr(self, "base"):
            return
        Animation.cancel_all(self, "bg")
        if state == "down":
            self.bg = [min(1, c + 0.18) for c in self.base[:3]] + [1]
        else:
            Animation(bg=self.base, duration=0.2).start(self)

    def on_release(self):
        if self.last_touch and self.last_touch.ud.get("swiped"):
            return                      # the finger was swiping, not tapping
        if self.on_tap:
            self.on_tap()


class IconBtn(Btn):
    """Button with a drawn icon, optionally above a caption."""

    def __init__(self, icon, size_dp=8, tint=TEXT, centre=0.5, **kw):
        super().__init__(**kw)
        self.icon, self.size_dp = icon, size_dp
        self.tint, self.centre = tint, centre
        self.bind(pos=self.redraw, size=self.redraw)

    def redraw(self, *_):
        self.canvas.after.clear()
        half = min(dp(self.size_dp), self.height * 0.28)
        with self.canvas.after:
            Color(rgba=self.tint)
            draw_icon(self.icon, self.center_x,
                      self.y + self.height * self.centre, half)


class RepeatBtn(Btn):
    """Acts once on press, then repeats while held."""

    def __init__(self, action, **kw):
        self._event = None
        super().__init__(**kw)
        self.action = action

    def on_press(self):
        self.action()
        self._event = Clock.schedule_once(self._start, 0.4)

    def _start(self, _):
        self._event = Clock.schedule_interval(lambda dt: self.action(), 0.09)

    def on_state(self, widget, state):
        super().on_state(widget, state)
        if state == "normal" and self._event:
            self._event.cancel()
            self._event = None


def text_label(text="", size=16, color=TEXT, halign="left", valign="middle",
               **kw):
    lbl = Label(text=text, font_size=sp(size), color=color, halign=halign,
                valign=valign, **kw)
    lbl.bind(size=lambda w, s: setattr(w, "text_size", s))
    return lbl


class DarkInput(TextInput):
    side = 10       # left/right padding in dp

    def __init__(self, **kw):
        kw.setdefault("font_size", sp(22))
        super().__init__(
            multiline=False, background_normal="", background_active="",
            background_color=KEY, foreground_color=TEXT, cursor_color=CYAN,
            hint_text_color=MUTED, write_tab=False, **kw)
        self.bind(size=self._pad, font_size=self._pad)

    def _pad(self, *_):
        gap = max(0, (self.height - self.line_height) / 2)
        self.padding = [dp(self.side), gap, dp(self.side), gap]


class NumberInput(DarkInput):
    def __init__(self, **kw):
        super().__init__(input_type="number", **kw)

    def insert_text(self, substring, from_undo=False):
        out = ""
        for ch in substring.replace(",", "."):
            if ch.isdigit():
                out += ch
            elif ch == "." and "." not in self.text + out:
                out += ch
            elif ch == "-" and self.cursor_index() == 0 and "-" not in self.text:
                out += ch
        return super().insert_text(out, from_undo=from_undo)

    def value(self):
        try:
            number = float(self.text)
        except ValueError:
            return None
        return number if math.isfinite(number) else None


class DarkOption(SpinnerOption):
    def __init__(self, **kw):
        kw.update(background_normal="", background_color=OP, color=TEXT,
                  height=dp(44), font_size=sp(16))
        super().__init__(**kw)


def spinner(**kw):
    return Spinner(option_cls=DarkOption, background_normal="",
                   background_down="", background_color=KEY, color=TEXT,
                   font_size=sp(17), **kw)


# ---------------------------------------------------------------- calculator
CURSOR = "[color=FFC857]|[/color]"


class CalculatorScreen(Screen):
    ANGLES = ("DEG", "RAD", "GRAD")
    BINARY = ("+", "−", "×", "÷", "^", "root", "C", "P")
    CLOSED = (")", "π", "e", "Ans", "M", "!", "%")

    # (name, key label, SHIFT label)
    SCI = [
        ("shift", "SHIFT", ""), ("drg", "DRG", ""), ("left", "", "start"),
        ("right", "", "end"), ("up", "", ""), ("down", "", ""),
        ("hyp", "HYP", ""), ("mr", "MR", "MC"), ("ms", "MS", ""),
        ("mplus", "M+", "M−"), ("ncr", "nCr", "nPr"), ("neg", "±", ""),
        ("sin", "sin", "sin[sup]-1[/sup]"),
        ("cos", "cos", "cos[sup]-1[/sup]"),
        ("tan", "tan", "tan[sup]-1[/sup]"),
        ("ln", "ln", "e[sup]x[/sup]"), ("log", "log", "log[sub]a[/sub]"),
        ("fact", "x!", "1/x"),
        ("(", "(", "abs"), (")", ")", ","),
        ("sqrt", "√", "[sup]3[/sup]√"),
        ("sq", "x[sup]2[/sup]", "x[sup]3[/sup]"),
        ("pow", "y[sup]x[/sup]", "[sup]x[/sup]√"), ("pi", "π", "e"),
    ]
    PAD = ["7", "8", "9", "del", "ac",
           "4", "5", "6", "×", "÷",
           "1", "2", "3", "+", "−",
           "0", ".", "%", "Ans", "="]
    PAD_SHIFT = {"ac": "history", "3": "convert", "0": "×10[sup]x[/sup]",
                 ".": "random"}
    # name: (normal tokens, SHIFT tokens)
    INSERT = {
        "ln": (["ln("], ["e", "^", "("]), "log": (["log("], ["log("]),
        "fact": (["!"], ["^", "(", "−", "1", ")"]), "ncr": (["C"], ["P"]),
        "(": (["("], ["abs("]), ")": ([")"], [","]),
        "sqrt": (["√("], ["cbrt("]), "sq": (["^", "2"], ["^", "3"]),
        "pow": (["^"], ["root"]), "pi": (["π"], ["e"]),
    }

    def __init__(self, app, **kw):
        super().__init__(**kw)
        self.app = app
        self.tokens, self.cur = [], 0
        self.angle = "DEG"
        self.shift = self.hyp = self.done = False
        self.ans = self.mem = 0.0
        self.hist_i = -1
        self.sci_visible = True
        self.keys = {}

        root = BoxLayout(orientation="vertical", padding=dp(8), spacing=dp(6))

        display = Card(orientation="vertical", padding=(dp(12), dp(8)),
                       color=hx("#151428"), size_hint_y=0.23)
        bar = BoxLayout(size_hint_y=None, height=dp(28), spacing=dp(8))
        self.status = text_label("", 13, AMBER, markup=True, bold=True)
        self.sci_btn = Btn(text="Scientific", base=KEY, color=AMBER, radius=9,
                           font_size=sp(13), size_hint_x=None, width=dp(96),
                           on_tap=self.toggle_sci)
        bar.add_widget(self.status)
        bar.add_widget(self.sci_btn)
        display.add_widget(bar)
        self.expr_lbl = text_label("", 22, markup=True, valign="top")
        self.result_lbl = text_label("", 38, halign="right", size_hint_y=0.8,
                                     shorten=True, max_lines=1)
        display.add_widget(self.expr_lbl)
        display.add_widget(self.result_lbl)
        root.add_widget(display)

        self.sci = GridLayout(cols=6, spacing=(dp(5), dp(2)), size_hint_y=0.33)
        for name, label, alt in self.SCI:
            base = {"shift": SHIFT, "left": OP, "right": OP, "up": OP,
                    "down": OP}.get(name, FUNC)
            icon = name if name in ("left", "right", "up", "down") else None
            self.sci.add_widget(
                self.make_key(name, label, alt, base, 15, icon))
        root.add_widget(self.sci)

        pad = GridLayout(cols=5, spacing=(dp(6), dp(2)), size_hint_y=0.44)
        labels = {"del": "DEL", "ac": "AC"}
        for name in self.PAD:
            base = NUM if name.isdigit() or name == "." else KEY
            if name in ("×", "÷", "+", "−"):
                base = OP
            elif name in ("del", "ac"):
                base = DANGER
            elif name == "=":
                base = ACCENT
            size = 17 if name in ("del", "ac", "Ans") else 24
            pad.add_widget(self.make_key(name, labels.get(name, name),
                                         self.PAD_SHIFT.get(name, ""), base,
                                         size))
        root.add_widget(pad)
        self.add_widget(root)
        self.update_status()
        self.render()

    def make_key(self, name, label, alt, base, size, icon=None):
        cell = BoxLayout(orientation="vertical")
        cell.add_widget(Label(text=alt, markup=True, color=AMBER,
                              font_size=sp(10), size_hint_y=None,
                              height=dp(13)))
        kw = dict(base=base, radius=11, font_size=sp(size),
                  on_tap=lambda n=name: self.tap(n))
        key = IconBtn(icon, 6, **kw) if icon else Btn(text=label, **kw)
        self.keys[name] = key
        cell.add_widget(key)
        return cell

    # -- key handling
    def tap(self, name):
        if name == "shift":
            self.shift = not self.shift
            return self.update_status()
        if name == "hyp":
            self.hyp = not self.hyp
            return self.update_status()

        shift, hyp, self.shift = self.shift, self.hyp, False
        if name not in ("up", "down"):
            self.hist_i = -1

        if name == "=":
            self.equals()
        elif name == "ac":
            if shift:
                self.app.go("history")
            else:
                self.clear()
        elif name == "del":
            self.delete()
        elif name == "drg":
            i = self.ANGLES.index(self.angle)
            self.angle = self.ANGLES[(i + 1) % 3]
            if not self.done:
                self.render()
        elif name in ("left", "right"):
            self.move(-1 if name == "left" else 1, jump=shift)
        elif name in ("up", "down"):
            self.recall(1 if name == "up" else -1)
        elif name == "mr":
            if shift:
                self.mem = 0.0
                self.message("Memory cleared", MUTED)
            else:
                self.insert(["M"])
        elif name in ("ms", "mplus"):
            self.store(name, shift)
        elif name == "neg":
            self.negate()
        elif name in ("sin", "cos", "tan"):
            self.hyp = False
            self.insert([("a" if shift else "") + name
                         + ("h" if hyp else "") + "("])
        elif name == "3" and shift:
            value = self.current_value()
            self.app.send_to_converter(1.0 if value is None else value)
        elif name == "0" and shift:
            self.exponent()
        elif name == "." and shift:
            self.insert(list("{:.6f}".format(random.random())), number=True)
        elif name in self.INSERT:
            self.insert(list(self.INSERT[name][1 if shift else 0]))
            if name == "log" and shift:
                self.message("log(base , x): comma is SHIFT then )", MUTED)
        else:
            self.insert([name])
        self.update_status()

    def insert(self, new, number=False):
        if self.done:
            keep = new[0] in self.BINARY or new[0] in ("!", "%")
            self.tokens = ["Ans"] if keep else []
            self.cur, self.done = len(self.tokens), False
        prev = self.tokens[self.cur - 1] if self.cur else ""
        first = new[0]

        if first in self.BINARY or first in ("!", "%"):
            opening = not prev or prev.endswith("(") or prev == ","
            if opening and first not in ("−", "+"):
                return self.render()
            exponent_sign = prev == "E" and first in ("+", "−")
            negative = first == "−" and prev in ("×", "÷", "^")
            if first in self.BINARY and prev in self.BINARY \
                    and not (exponent_sign or negative):
                while self.cur and self.tokens[self.cur - 1] in self.BINARY:
                    self.cur -= 1
                    del self.tokens[self.cur]
                if not self.cur and first != "−":
                    return self.render()

        closed = prev in self.CLOSED
        if new == ["."]:
            left = re.search(r"[\d.]*$", "".join(self.tokens[:self.cur]))
            right = re.match(r"[\d.]*", "".join(self.tokens[self.cur:]))
            if closed:
                new = ["×", "0", "."]
            elif "." in left.group() + right.group():
                return
            elif not left.group():
                new = ["0", "."]
        elif number and (closed or prev.isdigit() or prev == "."):
            new = ["×"] + new
        elif first.isdigit() and closed:
            new = ["×"] + new

        if len(self.tokens) + len(new) <= 150:
            self.tokens[self.cur:self.cur] = new
            self.cur += len(new)
        self.render()

    def exponent(self):
        if self.done:
            self.insert(["1", "E"])
        elif self.cur and (self.tokens[self.cur - 1].isdigit()
                           or self.tokens[self.cur - 1] == "."):
            left = "".join(self.tokens[:self.cur])
            if not re.search(r"E[\d.]*$", left):
                self.insert(["E"])
        else:
            self.insert(["1", "E"], number=True)

    def negate(self):
        if self.done:
            self.tokens, self.cur, self.done = ["Ans"], 1, False
        t, j = self.tokens, self.cur
        while j and (t[j - 1].isdigit() or t[j - 1] in (".", "E")
                     or (t[j - 1] in ("+", "−") and j > 1 and t[j - 2] == "E")):
            j -= 1
        if j == self.cur and j and t[j - 1] in ("π", "e", "Ans", "M"):
            j -= 1
        unary = j and t[j - 1] == "−" and (
            j == 1 or t[j - 2] in self.BINARY or t[j - 2].endswith("(")
            or t[j - 2] == ",")
        if unary:
            del t[j - 1]
            self.cur -= 1
        else:
            t.insert(j, "−")
            self.cur += 1
        self.render()

    def delete(self):
        if self.done:
            return self.clear()
        if self.cur:
            self.cur -= 1
            del self.tokens[self.cur]
        self.render()

    def clear(self):
        self.tokens, self.cur, self.done = [], 0, False
        self.render()

    def move(self, step, jump=False):
        if self.done:                   # edit the finished expression
            self.done = False
            self.cur = len(self.tokens) if step < 0 else 0
        elif jump:
            self.cur = 0 if step < 0 else len(self.tokens)
        else:
            self.cur = max(0, min(len(self.tokens), self.cur + step))
        self.render()

    def recall(self, step):
        past = [h for h in self.app.history if h.get("kind", "calc") == "calc"]
        if not past:
            return self.message("No history yet", MUTED)
        self.hist_i = max(-1, min(len(past) - 1, self.hist_i + step))
        if self.hist_i < 0:
            return self.clear()
        try:
            self.tokens = split_keys(past[self.hist_i]["e"])
        except CalcError:
            self.tokens = []
        self.cur, self.done = len(self.tokens), False
        self.render()

    def current_value(self):
        if self.done:
            return self.ans
        try:
            return evaluate("".join(self.tokens), self.angle, self.ans,
                            self.mem)
        except CalcError:
            return None

    def store(self, name, shift):
        value = self.current_value()
        if value is None:
            return self.message("Nothing to store", ERROR)
        if name == "ms":
            new = value
        else:
            new = self.mem - value if shift else self.mem + value
        if not math.isfinite(new):
            return self.message("Too large", ERROR)
        self.mem = new
        self.message("Memory = " + fmt(new), CYAN)

    def literal(self, i):
        """Replace Ans / M by their numbers so history stays correct."""
        tok = self.tokens[i]
        if tok not in ("Ans", "M"):
            return tok
        text = fmt(self.ans if tok == "Ans" else self.mem)
        around = self.tokens[max(0, i - 1):i] + self.tokens[i + 1:i + 2]
        glued = any(a.isdigit() or a in (".", "Ans", "M") for a in around)
        if glued or not text.replace(".", "").isdigit():
            text = "(" + text + ")"
        return text

    def equals(self):
        if not self.tokens or self.done:
            return
        try:
            value = evaluate("".join(self.tokens), self.angle, self.ans,
                             self.mem)
        except CalcError as err:
            return self.message(str(err), ERROR)
        shown = "".join(self.literal(i) for i in range(len(self.tokens)))
        self.ans, self.done = value, True
        result = fmt(value)
        self.expr_lbl.text = self.window(len(self.tokens), False) + " ="
        self.set_result(result, TEXT)
        self.app.add_history(shown, result, value)
        self.result_lbl.opacity = 0.2
        Animation(opacity=1, duration=0.25).start(self.result_lbl)

    def load_value(self, value):
        self.ans, self.done = value, False
        self.tokens = split_keys(fmt(value))
        if value < 0:
            self.tokens = ["("] + self.tokens + [")"]
        self.cur = len(self.tokens)
        self.render()

    # -- display
    def window(self, cursor, show_cursor=True, budget=44):
        """The part of the expression around the cursor."""
        parts = [pretty(t) for t in self.tokens]
        start = end = cursor
        used = 0
        while used < budget and (start > 0 or end < len(parts)):
            if start > 0:
                start -= 1
                used += len(parts[start])
            if end < len(parts) and used < budget:
                used += len(parts[end])
                end += 1
        text = "".join(parts[start:cursor])
        text += CURSOR if show_cursor else ""
        text += "".join(parts[cursor:end])
        return ("…" if start else "") + text + ("…" if end < len(parts) else "")

    def set_result(self, text, color, size=38):
        if len(text) > 14:
            size = min(size, max(20, 38 * 14 / len(text)))
        self.result_lbl.font_size = sp(size)
        self.result_lbl.color = color
        self.result_lbl.text = text

    def message(self, text, color):
        self.set_result(text, color, 17)

    def render(self):
        self.expr_lbl.text = self.window(self.cur)
        text = "".join(self.tokens)
        if not text:
            return self.set_result("0", MUTED)
        value = self.current_value()
        self.set_result("" if value is None else fmt(value), MUTED, 30)

    def update_status(self):
        flags = [self.angle]
        if self.shift:
            flags.append("SHIFT")
        if self.hyp:
            flags.append("HYP")
        if self.mem:
            flags.append("M")
        self.status.text = "   ".join(flags)
        self.keys["shift"].set_base(hx("#FF9A6C") if self.shift else SHIFT)
        self.keys["hyp"].set_base(ACCENT if self.hyp else FUNC)

    def toggle_sci(self):
        self.sci_visible = show = not self.sci_visible
        self.sci_btn.text = "Scientific" if show else "Basic"
        self.shift = self.hyp = False
        self.update_status()
        self.sci.disabled = not show
        Animation.cancel_all(self.sci)
        Animation(size_hint_y=0.33 if show else 0.0001,
                  opacity=1 if show else 0,
                  duration=0.22, t="out_quad").start(self.sci)


# ---------------------------------------------------------------- history
class HistoryScreen(Screen):
    def __init__(self, app, **kw):
        super().__init__(**kw)
        self.app = app
        root = BoxLayout(orientation="vertical", padding=dp(12), spacing=dp(10))
        head = BoxLayout(size_hint_y=None, height=dp(44))
        head.add_widget(text_label("History", 24, bold=True))
        head.add_widget(Btn(text="Clear all", base=KEY, color=ERROR,
                            font_size=sp(14), size_hint_x=None, width=dp(100),
                            on_tap=self.clear))
        root.add_widget(head)
        root.add_widget(text_label("Tap an entry to reuse its result", 13,
                                   MUTED, size_hint_y=None, height=dp(20)))
        scroll = ScrollView(bar_width=dp(3))
        self.list = GridLayout(cols=1, spacing=dp(8), size_hint_y=None)
        self.list.bind(minimum_height=self.list.setter("height"))
        scroll.add_widget(self.list)
        root.add_widget(scroll)
        self.add_widget(root)

    def on_pre_enter(self, *_):
        self.rebuild()

    def rebuild(self):
        self.list.clear_widgets()
        if not self.app.history:
            self.list.add_widget(text_label(
                "No calculations yet", 16, MUTED, "center",
                size_hint_y=None, height=dp(120)))
        for item in self.app.history:
            expr = pretty(item["e"])
            if len(expr) > 34:
                expr = "…" + expr[-31:]
            self.list.add_widget(Btn(
                base=CARD, halign="right", font_size=sp(15),
                size_hint_y=None, height=dp(86), padding=(dp(14), dp(6)),
                text="[color=9A9AB8]{}\n{}[/color]\n[size={}][b]= {}[/b][/size]"
                .format(item["t"], expr, int(sp(22)), item["r"]),
                on_tap=lambda v=item["v"]: self.app.reuse(v)))

    def clear(self):
        self.app.history = []
        self.app.save_history()
        self.rebuild()


# ---------------------------------------------------------------- converter
class ConverterScreen(Screen):
    def __init__(self, app, **kw):
        super().__init__(**kw)
        self.app = app
        self.category = "Length"
        self.output = None
        self.pages = ScreenManager(transition=SlideTransition(duration=0.2))
        self.pages.add_widget(self.build_home())
        self.pages.add_widget(self.build_detail())
        self.add_widget(self.pages)
        self.input.bind(text=self.update)
        self.src.bind(text=self.update)
        self.dst.bind(text=self.update)
        self.set_category("Length")
        self.filter()

    def build_home(self):
        page = Screen(name="home")
        root = BoxLayout(orientation="vertical", padding=dp(12), spacing=dp(10))
        head = BoxLayout(size_hint_y=None, height=dp(44))
        head.add_widget(text_label("Unit Converter", 24, bold=True))
        head.add_widget(IconBtn("Time", 11, CYAN, base=KEY, size_hint_x=None,
                                width=dp(46),
                                on_tap=lambda: self.app.go("history")))
        root.add_widget(head)
        self.search = DarkInput(hint_text="Search category or unit",
                                font_size=sp(17), size_hint_y=None,
                                height=dp(46))
        self.search.bind(text=self.filter)
        root.add_widget(self.search)
        self.note = text_label("", 13, CYAN, size_hint_y=None, height=0)
        root.add_widget(self.note)
        scroll = ScrollView(bar_width=dp(3))
        self.grid = GridLayout(cols=2, spacing=dp(10), size_hint_y=None)
        self.grid.bind(minimum_height=self.grid.setter("height"))
        scroll.add_widget(self.grid)
        root.add_widget(scroll)
        self.tiles = {
            name: IconBtn(name, 20, CYAN, 0.62, text=name, base=CARD,
                          font_size=sp(15), valign="bottom",
                          padding=(0, dp(12)), size_hint_y=None,
                          height=dp(104),
                          on_tap=lambda n=name: self.open(n))
            for name in UNITS}
        page.add_widget(root)
        return page

    def build_detail(self):
        page = Screen(name="detail")
        root = BoxLayout(orientation="vertical", padding=dp(12), spacing=dp(8))
        head = BoxLayout(size_hint_y=None, height=dp(44), spacing=dp(12))
        head.add_widget(IconBtn("left", 8, base=KEY, size_hint_x=None,
                                width=dp(46), on_tap=self.back))
        self.title = text_label("", 22, bold=True)
        head.add_widget(self.title)
        root.add_widget(head)

        card = Card(orientation="vertical", padding=dp(12), spacing=dp(8),
                    size_hint_y=None, height=dp(290))
        self.src = spinner(size_hint_y=None, height=dp(42))
        card.add_widget(self.src)
        row = BoxLayout(size_hint_y=None, height=dp(50), spacing=dp(8))
        self.input = NumberInput(text="1", hint_text="Enter value")
        row.add_widget(self.input)
        row.add_widget(Btn(text="+/−", base=KEY, size_hint_x=None,
                           width=dp(62), on_tap=self.negate))
        card.add_widget(row)
        card.add_widget(Btn(text="Swap units", base=OP, font_size=sp(15),
                            size_hint_y=None, height=dp(36),
                            on_tap=self.swap))
        self.dst = spinner(size_hint_y=None, height=dp(42))
        card.add_widget(self.dst)
        self.result = text_label("", 26, CYAN, "center", bold=True,
                                 size_hint_y=None, height=dp(64))
        self.result.bind(text=self.fit_result, width=self.fit_result)
        card.add_widget(self.result)
        root.add_widget(card)

        self.save_btn = Btn(text="Save to history", base=ACCENT,
                            font_size=sp(15), size_hint_y=None, height=dp(42),
                            on_tap=self.save)
        root.add_widget(self.save_btn)
        root.add_widget(text_label("All units", 13, MUTED, size_hint_y=None,
                                   height=dp(22)))
        scroll = ScrollView(bar_width=dp(3))
        self.table = GridLayout(cols=2, size_hint_y=None,
                                row_default_height=dp(28),
                                row_force_default=True,
                                padding=(0, 0, dp(8), 0))
        self.table.bind(minimum_height=self.table.setter("height"))
        scroll.add_widget(self.table)
        root.add_widget(scroll)
        page.add_widget(root)
        return page

    def filter(self, *_):
        query = self.search.text.strip().lower()
        self.grid.clear_widgets()
        for name, units in UNITS.items():
            if not query or query in name.lower() \
                    or any(query in u.lower() for u in units):
                self.grid.add_widget(self.tiles[name])
        if not self.grid.children:
            self.grid.add_widget(text_label("No match", 16, MUTED,
                                            size_hint_y=None, height=dp(60)))

    def set_category(self, name):
        self.category = self.title.text = name
        self.src.values = self.dst.values = list(UNITS[name])
        self.src.text, self.dst.text = DEFAULTS[name]
        self.update()

    def open(self, name):
        self.note.text, self.note.height = "", 0
        self.set_category(name)
        self.pages.transition.direction = "left"
        self.pages.current = "detail"

    def back(self):
        self.input.focus = False
        self.pages.transition.direction = "right"
        self.pages.current = "home"

    def prefill(self, value):
        self.input.text = "{:.12g}".format(value)
        self.note.text = "Pick a category to convert " + fmt(value)
        self.note.height = dp(20)
        self.pages.current = "home"

    def swap(self):
        self.src.text, self.dst.text = self.dst.text, self.src.text

    def negate(self):
        t = self.input.text
        self.input.text = t[1:] if t.startswith("-") else "-" + t

    def fit_result(self, *_):
        """Shrink the font until the whole answer fits on one line."""
        label, size = self.result, 26
        while size > 11:
            probe = CoreLabel(font_size=sp(size), bold=True)
            if probe.get_extents(label.text)[0] <= label.width - dp(8):
                break
            size -= 1
        label.font_size = sp(size)

    def safe_convert(self, value, dst):
        try:
            out = convert(self.category, value, self.src.text, dst)
        except (ZeroDivisionError, OverflowError, KeyError):
            return None
        return float("%.10g" % out) if math.isfinite(out) else None

    def update(self, *_):
        value = self.input.value()
        units = UNITS[self.category]
        self.table.clear_widgets()
        self.output = None
        self.save_btn.text = "Save to history"
        if value is None or self.src.text not in units \
                or self.dst.text not in units:
            self.result.text = "…"
            return
        self.output = self.safe_convert(value, self.dst.text)
        self.result.text = "Not defined" if self.output is None else \
            "{} {}".format(fmt(self.output), self.dst.text)
        for unit in units:
            out = self.safe_convert(value, unit)
            self.table.add_widget(text_label(unit, 14, MUTED))
            self.table.add_widget(text_label(
                "—" if out is None else fmt(out), 14, TEXT, "right"))

    def save(self):
        if self.output is None or self.save_btn.text == "Saved":
            return
        self.app.add_history(
            "{} {} to {}".format(fmt(self.input.value()), self.src.text,
                                self.dst.text),
            "{} {}".format(fmt(self.output), self.dst.text),
            self.output, kind="convert")
        self.save_btn.text = "Saved"


# ---------------------------------------------------------------- BMI
class BMIScale(Widget):
    """Coloured bar from BMI 15 to 40 with an animated pointer."""
    value = NumericProperty(15)
    PARTS = [(15, 18.5, "#4EA8FF"), (18.5, 25, "#43D17C"),
             (25, 30, "#FFB547"), (30, 40, "#FF6B81")]

    def __init__(self, **kw):
        super().__init__(**kw)
        self.bind(pos=self.draw, size=self.draw, value=self.draw)

    def draw(self, *_):
        self.canvas.clear()
        x, y, w = self.x, self.y + dp(2), self.width
        with self.canvas:
            for low, high, color in self.PARTS:
                Color(rgba=hx(color))
                RoundedRectangle(
                    pos=(x + w * (low - 15) / 25, y),
                    size=(w * (high - low) / 25 - dp(2), dp(10)),
                    radius=[dp(4)])
            px = x + w * (min(40, max(15, self.value)) - 15) / 25
            top = y + dp(13)
            Color(rgba=TEXT)
            Triangle(points=[px, top, px - dp(7), top + dp(11),
                             px + dp(7), top + dp(11)])


class HSlider(Widget):
    value = NumericProperty(170)
    low = NumericProperty(90)
    high = NumericProperty(230)

    def __init__(self, on_change, **kw):
        super().__init__(**kw)
        self.on_change = on_change
        self.bind(pos=self.draw, size=self.draw, value=self.draw,
                  low=self.draw, high=self.draw)

    def draw(self, *_):
        self.canvas.clear()
        pad, knob = dp(12), dp(22)
        span = max(1, self.width - 2 * pad)
        frac = (self.value - self.low) / max(1, self.high - self.low)
        frac = min(1, max(0, frac))
        with self.canvas:
            Color(rgba=KEY)
            RoundedRectangle(pos=(self.x + pad, self.center_y - dp(3)),
                             size=(span, dp(6)), radius=[dp(3)])
            Color(rgba=CYAN)
            RoundedRectangle(pos=(self.x + pad, self.center_y - dp(3)),
                             size=(span * frac, dp(6)), radius=[dp(3)])
            Ellipse(pos=(self.x + pad + span * frac - knob / 2,
                         self.center_y - knob / 2), size=(knob, knob))

    def slide(self, x):
        pad = dp(12)
        frac = (x - self.x - pad) / max(1, self.width - 2 * pad)
        frac = min(1, max(0, frac))
        self.value = round(self.low + frac * (self.high - self.low))
        self.on_change(self.value)

    def on_touch_down(self, touch):
        if not self.collide_point(*touch.pos):
            return False
        touch.grab(self)
        self.slide(touch.x)
        return True

    def on_touch_move(self, touch):
        if touch.grab_current is self:
            self.slide(touch.x)
            return True
        return False

    def on_touch_up(self, touch):
        if touch.grab_current is self:
            touch.ungrab(self)
            return True
        return False


class BMIScreen(Screen):
    LB = 0.45359237

    def __init__(self, **kw):
        super().__init__(**kw)
        self.gender = "Male"
        self.height_cm = 170.0
        self.weight_kg = 65.0
        self.age = 20
        self.h_unit, self.w_unit = "cm", "kg"
        self._syncing = False
        self.pages = ScreenManager(transition=SlideTransition(duration=0.22))
        self.pages.add_widget(self.build_form())
        self.pages.add_widget(self.build_result())
        self.add_widget(self.pages)
        self.set_gender("Male")
        self.set_height_unit("cm")

    def build_form(self):
        page = Screen(name="form")
        root = BoxLayout(orientation="vertical", padding=dp(12), spacing=dp(10))
        root.add_widget(text_label("BMI Calculator", 24, bold=True,
                                   size_hint_y=None, height=dp(36)))

        row = BoxLayout(spacing=dp(10), size_hint_y=0.24)
        self.gender_btns = {}
        for name in ("Male", "Female"):
            b = IconBtn(name, 22, TEXT, 0.62, text=name, base=CARD,
                        font_size=sp(15), valign="bottom",
                        padding=(0, dp(10)),
                        on_tap=lambda n=name: self.set_gender(n))
            self.gender_btns[name] = b
            row.add_widget(b)
        root.add_widget(row)

        card = Card(orientation="vertical", padding=dp(12), spacing=dp(2),
                    size_hint_y=0.34)
        head = BoxLayout(size_hint_y=None, height=dp(30), spacing=dp(6))
        head.add_widget(text_label("Height", 15, MUTED))
        self.h_btns = {}
        for unit in ("cm", "ft", "in"):
            b = Btn(text=unit, font_size=sp(13), size_hint_x=None,
                    width=dp(38), radius=12,
                    on_tap=lambda u=unit: self.set_height_unit(u))
            self.h_btns[unit] = b
            head.add_widget(b)
        card.add_widget(head)
        self.height_lbl = text_label("", 40, halign="center", bold=True)
        card.add_widget(self.height_lbl)
        row = BoxLayout(size_hint_y=None, height=dp(38), spacing=dp(6))
        self.slider = HSlider(self.on_slider)
        for sign in (-1, 1):
            b = RepeatBtn(lambda s=sign: self.step_height(s),
                          text="−" if sign < 0 else "+", base=KEY,
                          size_hint_x=None, width=dp(38), radius=12)
            if sign > 0:
                row.add_widget(self.slider)
            row.add_widget(b)
        card.add_widget(row)
        root.add_widget(card)

        row = BoxLayout(spacing=dp(10), size_hint_y=0.28)
        self.w_unit_btn = Btn(text="kg  (tap for lb)", base=KEY,
                              font_size=sp(12), radius=10,
                              on_tap=self.toggle_weight_unit)
        weight, self.weight_in = self.stepper("Weight", self.step_weight,
                                              self.w_unit_btn)
        age, self.age_in = self.stepper(
            "Age", self.step_age,
            text_label("years", 13, MUTED, "center"))
        row.add_widget(weight)
        row.add_widget(age)
        root.add_widget(row)
        self.weight_in.text, self.age_in.text = "65", "20"
        self.weight_in.bind(text=self.on_weight)
        self.age_in.bind(text=self.on_age)

        self.error = text_label("", 13, ERROR, "center", size_hint_y=None,
                                height=dp(18))
        root.add_widget(self.error)
        root.add_widget(Btn(text="Calculate", base=CYAN, color=DARK, bold=True,
                            size_hint_y=None, height=dp(52),
                            on_tap=self.calculate))
        page.add_widget(root)
        return page

    def stepper(self, title, step, footer):
        card = Card(orientation="vertical", padding=dp(7), spacing=dp(4))
        card.add_widget(text_label(title, 15, MUTED, "center",
                                   size_hint_y=0.7))
        row = BoxLayout(spacing=dp(2), size_hint_y=None, height=dp(44))
        field = NumberInput(halign="center", font_size=sp(23))
        field.background_color = CARD
        field.side = 1
        field.bind(text=lambda w, t: setattr(
            w, "font_size", sp(23 if len(t) <= 3 else 18)))
        for sign in (-1, 1):
            b = RepeatBtn(lambda s=sign: step(s), base=CYAN, color=DARK,
                          text="−" if sign < 0 else "+", bold=True,
                          size_hint_x=None, width=dp(30), radius=10)
            if sign > 0:
                row.add_widget(field)
            row.add_widget(b)
        card.add_widget(row)
        footer.size_hint_y = 0.7
        card.add_widget(footer)
        return card, field

    def build_result(self):
        page = Screen(name="result")
        root = BoxLayout(orientation="vertical", padding=dp(12), spacing=dp(10))
        root.add_widget(text_label("Your result", 24, bold=True,
                                   size_hint_y=None, height=dp(36)))
        card = Card(orientation="vertical", padding=dp(16), spacing=dp(4),
                    size_hint_y=0.5)
        self.category = text_label("", 20, halign="center", bold=True,
                                   size_hint_y=0.4)
        self.number = text_label("", 60, halign="center", bold=True)
        self.scale = BMIScale(size_hint_y=None, height=dp(30))
        self.range_lbl = text_label("", 13, MUTED, "center", size_hint_y=0.45)
        self.summary = text_label("", 12, MUTED, "center", size_hint_y=0.3)
        for w in (self.category, self.number, self.scale, self.range_lbl,
                  self.summary):
            card.add_widget(w)
        root.add_widget(card)

        advice = Card(padding=dp(14), size_hint_y=0.5)
        self.advice_scroll = ScrollView(bar_width=dp(3))
        self.advice = Label(font_size=sp(14), color=TEXT, size_hint_y=None,
                            halign="left", valign="top")
        self.advice.bind(
            width=lambda w, v: setattr(w, "text_size", (v, None)),
            texture_size=lambda w, s: setattr(w, "height", s[1]))
        self.advice_scroll.add_widget(self.advice)
        advice.add_widget(self.advice_scroll)
        root.add_widget(advice)
        root.add_widget(Btn(text="Re-calculate", base=CYAN, color=DARK,
                            bold=True, size_hint_y=None, height=dp(52),
                            on_tap=self.back))
        page.add_widget(root)
        return page

    # -- inputs
    def set_gender(self, name):
        self.gender = name
        for key, b in self.gender_btns.items():
            b.set_base(ACCENT if key == name else CARD)

    def height_text(self):
        if self.h_unit == "cm":
            return "{:.0f} cm".format(self.height_cm)
        inches = int(round(self.height_cm / 2.54))
        if self.h_unit == "in":
            return "{} in".format(inches)
        return "{} ft {} in".format(*divmod(inches, 12))

    def set_height_unit(self, unit):
        self.h_unit = unit
        for key, b in self.h_btns.items():
            b.set_base(CYAN if key == unit else KEY)
            b.color = DARK if key == unit else TEXT
        metric = unit == "cm"
        self.slider.low, self.slider.high = (90, 230) if metric else (36, 90)
        self.slider.value = round(self.height_cm / (1 if metric else 2.54))
        self.height_lbl.text = self.height_text()

    def on_slider(self, value):
        self.height_cm = value * (1 if self.h_unit == "cm" else 2.54)
        self.height_lbl.text = self.height_text()

    def step_height(self, sign):
        value = min(self.slider.high,
                    max(self.slider.low, self.slider.value + sign))
        self.slider.value = value
        self.on_slider(value)

    def weight_factor(self):
        return 1 if self.w_unit == "kg" else self.LB

    def on_weight(self, *_):
        if not self._syncing:
            value = self.weight_in.value()
            self.weight_kg = None if value is None \
                else value * self.weight_factor()

    def step_weight(self, sign):
        value = self.weight_in.value()
        value = 65 if value is None else value
        self.weight_in.text = "{:g}".format(max(1, round(value + sign, 1)))

    def toggle_weight_unit(self):
        self.w_unit = "lb" if self.w_unit == "kg" else "kg"
        other = "kg" if self.w_unit == "lb" else "lb"
        self.w_unit_btn.text = "{}  (tap for {})".format(self.w_unit, other)
        if self.weight_kg is not None:
            self._syncing = True
            self.weight_in.text = "{:g}".format(
                round(self.weight_kg / self.weight_factor(), 1))
            self._syncing = False

    def on_age(self, *_):
        value = self.age_in.value()
        self.age = None if value is None else int(value)

    def step_age(self, sign):
        age = 20 if self.age is None else self.age
        self.age_in.text = str(min(120, max(2, age + sign)))

    # -- result
    def calculate(self):
        self.weight_in.focus = self.age_in.focus = False
        kg, age = self.weight_kg, self.age
        if kg is None or not 10 <= kg <= 500:
            self.error.text = "Enter a weight between 10 and 500 kg"
            return
        if age is None or not 2 <= age <= 120:
            self.error.text = "Enter an age between 2 and 120"
            return
        self.error.text = ""
        metres = self.height_cm / 100
        bmi = round(kg / metres ** 2, 1)
        self.number.text = "{:.1f}".format(bmi)
        weight = "{:g} {}".format(round(kg / self.weight_factor(), 1),
                                  self.w_unit)
        self.summary.text = "{} · {} years · {} · {}".format(
            self.gender, age, self.height_text(), weight)

        if age < 20:        # adult categories don't apply
            self.category.text, self.category.color = "Under 20", CYAN
            self.scale.opacity = 0
            self.range_lbl.text = "Adult BMI ranges don't apply at this age."
            tips = ["For ages 2 to 19, BMI is read from growth charts for "
                    "age and sex.",
                    "A doctor can tell you what this number means for you."]
        else:
            name, color = bmi_category(bmi)
            self.category.text, self.category.color = name, color
            self.scale.opacity = 1
            low = 18.5 * metres ** 2 / self.weight_factor()
            high = 24.9 * metres ** 2 / self.weight_factor()
            self.range_lbl.text = \
                "Normal range for your height: {:.1f} - {:.1f} {}".format(
                    low, high, self.w_unit)
            tips = ADVICE[name]
        self.advice.text = "\n\n".join("•  " + t for t in tips) + (
            "\n\nA guide only, not a diagnosis. BMI can't tell muscle from "
            "fat, and the formula is the same for men and women.")
        self.advice_scroll.scroll_y = 1
        self.scale.value = 15
        Animation(value=bmi, duration=0.7, t="out_cubic").start(self.scale)
        self.pages.transition.direction = "left"
        self.pages.current = "result"

    def back(self):
        self.pages.transition.direction = "right"
        self.pages.current = "form"


# ---------------------------------------------------------------- swiping
class SwipeManager(ScreenManager):
    """ScreenManager that reports quick horizontal swipes."""

    def __init__(self, on_swipe, **kw):
        super().__init__(**kw)
        self.on_swipe = on_swipe

    def draggable_at(self, pos):
        """True if the touch starts on something that needs its own drags."""
        for w in self.walk(restrict=True):
            if isinstance(w, (HSlider, RepeatBtn, TextInput, Spinner)) \
                    and w.collide_point(*w.to_widget(*pos)):
                return True
        return False

    @staticmethod
    def is_swipe(touch, start):
        dx, dy = touch.x - start[0], touch.y - start[1]
        return abs(dx) > dp(50) and abs(dx) > 1.8 * abs(dy)

    def on_touch_down(self, touch):
        if self.collide_point(*touch.pos) \
                and not touch.is_mouse_scrolling \
                and not self.draggable_at(touch.pos):
            touch.ud["swipe_start"] = touch.pos
        return super().on_touch_down(touch)

    def on_touch_move(self, touch):
        start = touch.ud.get("swipe_start")
        if start and self.is_swipe(touch, start):
            touch.ud["swiped"] = True
        return super().on_touch_move(touch)

    def on_touch_up(self, touch):
        start = touch.ud.pop("swipe_start", None)
        if start and self.is_swipe(touch, start) \
                and touch.time_update - touch.time_start < 0.8:
            touch.ud["swiped"] = True
            step = 1 if touch.x < start[0] else -1      # swipe left = next
            Clock.schedule_once(lambda dt: self.on_swipe(step))
        return super().on_touch_up(touch)


# ---------------------------------------------------------------- app
class Background(BoxLayout):
    """Vertical colour gradient behind the whole app."""

    def __init__(self, **kw):
        super().__init__(**kw)
        texture = Texture.create(size=(1, 2), colorfmt="rgba")
        pixels = [int(c * 255) for c in hx(BG_BOTTOM) + hx(BG_TOP)]
        texture.blit_buffer(bytes(pixels), colorfmt="rgba", bufferfmt="ubyte")
        texture.mag_filter = texture.min_filter = "linear"
        with self.canvas.before:
            Color(1, 1, 1, 1)
            self.rect = Rectangle(texture=texture)
        self.bind(pos=self._sync, size=self._sync)

    def _sync(self, *_):
        self.rect.pos, self.rect.size = self.pos, self.size


class CalculatorApp(App):
    title = "Calculator+"
    TABS = [("calc", "Calculator"), ("history", "History"),
            ("convert", "Convert"), ("bmi", "BMI")]

    def build(self):
        Window.clearcolor = hx(BG_BOTTOM)
        Window.softinput_mode = "below_target"
        self.history = self.load_history()
        self.icon = self.write_icon()

        self.manager = SwipeManager(
            self.swipe, transition=SlideTransition(duration=0.22))
        self.calc = CalculatorScreen(self, name="calc")
        self.converter = ConverterScreen(self, name="convert")
        self.bmi = BMIScreen(name="bmi")
        for screen in (self.calc, HistoryScreen(self, name="history"),
                       self.converter, self.bmi):
            self.manager.add_widget(screen)

        root = Background(orientation="vertical")
        root.add_widget(self.manager)
        nav = Card(size_hint_y=None, height=dp(56), padding=dp(5),
                   spacing=dp(5), radius=0)
        self.nav_btns = {}
        for name, title in self.TABS:
            b = Btn(text=title, base=CARD, color=MUTED, font_size=sp(14),
                    on_tap=lambda n=name: self.go(n))
            self.nav_btns[name] = b
            nav.add_widget(b)
        root.add_widget(nav)
        self.highlight("calc")
        Window.bind(on_keyboard=self.on_back)
        return root

    def go(self, name):
        if name == self.manager.current:
            return
        order = [n for n, _ in self.TABS]
        forward = order.index(name) > order.index(self.manager.current)
        self.manager.transition.direction = "left" if forward else "right"
        self.manager.current = name
        self.highlight(name)

    def swipe(self, step):
        current = self.manager.current
        if step < 0:                # swiping right first leaves a sub-page
            if current == "convert" \
                    and self.converter.pages.current == "detail":
                return self.converter.back()
            if current == "bmi" and self.bmi.pages.current == "result":
                return self.bmi.back()
        order = [n for n, _ in self.TABS]
        i = order.index(current) + step
        if 0 <= i < len(order):
            self.go(order[i])

    def highlight(self, name):
        for key, b in self.nav_btns.items():
            b.set_base(OP if key == name else CARD)
            b.color = TEXT if key == name else MUTED

    def on_back(self, _window, key, *args):
        if key != 27:               # Android back button
            return False
        current = self.manager.current
        if current == "convert" and self.converter.pages.current == "detail":
            self.converter.back()
        elif current == "bmi" and self.bmi.pages.current == "result":
            self.bmi.back()
        elif current != "calc":
            self.go("calc")
        else:
            return False
        return True

    def on_pause(self):
        return True

    def send_to_converter(self, value):
        self.converter.prefill(value)
        self.go("convert")

    # -- app icon
    def write_icon(self):
        """Unpack the embedded icon to disk, because Kivy needs a file path."""
        folder = os.path.dirname(self.history_path())
        path = os.path.join(folder, "calc_icon.png")
        try:
            with open(path, "wb") as f:
                f.write(base64.b64decode(ICON_B64))
        except OSError:
            return ""
        return path

    # -- history storage
    def history_path(self):
        try:
            folder = self.user_data_dir
        except Exception:   # some Android Python apps can't provide it
            folder = os.path.dirname(os.path.abspath(__file__))
        return os.path.join(folder, "calc_history.json")

    def load_history(self):
        try:
            with open(self.history_path(), encoding="utf-8") as f:
                data = json.load(f)
            return [d for d in data if {"e", "r", "v", "t"} <= set(d)]
        except (OSError, ValueError, TypeError):
            return []

    def save_history(self):
        try:
            with open(self.history_path(), "w", encoding="utf-8") as f:
                json.dump(self.history, f)
        except OSError:
            pass

    def add_history(self, expr, result, value, kind="calc"):
        stamp = datetime.now().strftime("%d %b, %H:%M")
        self.history.insert(0, {"e": expr, "r": result, "v": value,
                                "t": stamp, "kind": kind})
        del self.history[100:]
        self.save_history()

    def reuse(self, value):
        self.calc.load_value(value)
        self.go("calc")


if __name__ == "__main__":
    CalculatorApp().run()
