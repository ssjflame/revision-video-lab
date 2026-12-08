"""Six editable scenes rendered by Manim, with narration attached per scene.

MathTex uses LaTeX for equations. TransformMatchingTex preserves matching terms
between equations, while Create/Indicate draw attention to the changing operation.
The whole film is one Scene; each method is a separately identifiable lesson beat.
"""
import json
from pathlib import Path
from manim import *

HERE = Path(__file__).resolve().parent
INK = "#E8EEF8"
MUTED = "#9EADC5"
CYAN = "#59D9E8"
GOLD = "#FFC971"
GREEN = "#8DE4B1"

class EulerShift(Scene):
    def equation(self, *parts, y=0, size=58):
        obj = MathTex(*parts, font_size=size, color=INK)
        if obj.width > 12.1:
            obj.scale_to_fit_width(12.1)
        return obj.move_to(UP * y)

    def label(self, text, y, color=MUTED, size=26):
        obj = Text(text, font="DejaVu Sans", font_size=size, color=color)
        if obj.width > 12:
            obj.scale_to_fit_width(12)
        return obj.move_to(UP * y)

    def begin(self, index, title):
        self.started = self.time
        self.current = self.timings[index]
        segment_id = self.current["id"]
        self.add_sound(str(HERE / "audio" / f"{segment_id}.wav"), time_offset=0.25)
        eyebrow = self.label(f"EULER OPERATOR  /  {index+1:02} OF 06", 3.25, CYAN, 17)
        heading = self.label(title, 2.65, INK, 34)
        self.add(eyebrow)
        self.play(FadeIn(heading, shift=UP * 0.12), run_time=0.5)
        self.header = VGroup(eyebrow, heading)

    def finish(self):
        remaining = self.current["duration"] - (self.time - self.started) - 0.45
        if remaining > 0:
            self.wait(remaining)
        self.play(*[FadeOut(obj) for obj in list(self.mobjects)], run_time=0.45)

    def construct(self):
        self.timings = json.loads((HERE / "timing.json").read_text())

        self.begin(0, "An extra x. A different exponent.")
        eq = self.equation(r"\delta", r"=", r"x", r"\frac{d}{dx}", y=0.9, size=80)
        eq[0].set_color(CYAN)
        self.play(Write(eq), run_time=1.8)
        left = RoundedRectangle(width=4.7, height=1.0, corner_radius=0.15, color=CYAN).move_to(LEFT*3 + DOWN*0.8)
        right = left.copy().set_color(GOLD).move_to(RIGHT*3 + DOWN*0.8)
        self.play(Create(left), FadeIn(self.label("1. Differentiate", -0.8, CYAN, 27).move_to(left)), run_time=1)
        arrow = Arrow(left.get_right(),right.get_left(),buff=0.15,color=MUTED)
        self.play(GrowArrow(arrow), Create(right), FadeIn(self.label("2. Multiply by x", -0.8, GOLD, 27).move_to(right)), run_time=1)
        self.play(FadeIn(self.label("An instruction acting on a function", -1.9, MUTED, 25)))
        self.finish()

        self.begin(1, "First, see what delta actually does")
        line = self.equation(r"\delta(x^2)", r"=", r"x\frac{d}{dx}(x^2)", y=0.6)
        line[0].set_color(CYAN)
        self.play(Write(line), run_time=1.4)
        self.wait(0.7)
        next_line = self.equation(r"\delta(x^2)", r"=", r"x", r"\cdot", r"2x", y=0.6)
        next_line[-1].set_color(GOLD)
        self.play(TransformMatchingTex(line,next_line), run_time=1.2)
        self.play(FadeIn(self.label("Power rule: d(x²)/dx = 2x", -0.6, GOLD, 25)))
        self.wait(0.6)
        result = self.equation(r"\delta(x^2)", r"=", r"2", r"x^2", y=0.6)
        result[2].set_color(GOLD); result[3].set_color(CYAN)
        self.play(TransformMatchingTex(next_line,result), run_time=1)
        general = self.equation(r"\delta(x^c)=c\,x^c", y=-1.55, size=46).set_color(GREEN)
        self.play(Write(general), run_time=1)
        self.finish()

        self.begin(2, "Multiply FIRST. Then read the power.")
        line=self.equation(r"x",r"\cdot",r"x^2",r"=",r"x^{1+2}", y=0.8,size=74)
        line[0].set_color(GOLD);line[2].set_color(CYAN)
        self.play(Write(line),run_time=1.4)
        self.wait(1)
        result=self.equation(r"x",r"\cdot",r"x^2",r"=",r"x^3",y=0.8,size=74)
        result[0].set_color(GOLD);result[2].set_color(CYAN);result[4].set_color(GREEN)
        self.play(TransformMatchingTex(line,result),run_time=1.3)
        self.play(Circumscribe(result[4],color=GREEN),run_time=1)
        self.play(FadeIn(self.label("The INPUT has changed: x² → x³",-0.7,INK,30)),run_time=0.6)
        self.play(FadeIn(self.label("No mathematical teleportation required.",-1.65,MUTED,23)),run_time=0.5)
        self.finish()

        self.begin(3, "Same operator. New input.")
        line=self.equation(r"\delta(x^3)",r"=",r"x\frac{d}{dx}(x^3)",y=0.8)
        line[0].set_color(GREEN)
        self.play(Write(line),run_time=1.3)
        self.wait(0.7)
        step=self.equation(r"\delta(x^3)",r"=",r"x",r"\cdot",r"3x^2",y=0.8)
        step[-1].set_color(GOLD)
        self.play(TransformMatchingTex(line,step),run_time=1.3)
        self.wait(0.7)
        result=self.equation(r"\delta(x^3)",r"=",r"3",r"x^3",y=0.8)
        result[2].set_color(GOLD);result[3].set_color(GREEN)
        self.play(TransformMatchingTex(step,result),run_time=1.2)
        self.play(Indicate(result[2],color=GOLD),run_time=0.8)
        self.play(FadeIn(self.label("Current exponent: 3  →  coefficient: 3",-1.0,INK,28)))
        self.finish()

        self.begin(4, "This is where the +1 comes from")
        first=self.equation(r"\delta(x^c)",r"=",r"c",r"\,x^c",y=1.0,size=54)
        first[2].set_color(CYAN)
        second=self.equation(r"\delta(x\cdot x^c)",r"=",r"\delta(x^{c+1})",y=-0.1,size=54)
        self.play(Write(first),run_time=1)
        self.play(Write(second),run_time=1.3)
        self.wait(0.5)
        third=self.equation(r"\delta(x\cdot x^c)",r"=",r"(c+1)",r"x^{c+1}",y=-0.1,size=54)
        third[2].set_color(GOLD);third[3].set_color(GREEN)
        self.play(TransformMatchingTex(second,third),run_time=1.4)
        self.play(FadeIn(self.label("Read the WHOLE input before substituting.",-1.5,INK,27)))
        self.play(FadeIn(self.label("Here: x > 0. Delta is not globally equal to c.",-2.1,MUTED,20)))
        self.finish()

        self.begin(5, "Your turn: what comes out?")
        question=self.equation(r"\delta(x\cdot x^3)",r"=",r"?",y=0.9,size=76)
        question[2].set_color(GOLD)
        self.play(Write(question),run_time=1.3)
        hint=self.label("Combine the powers first.",-0.55,MUTED,28)
        self.play(FadeIn(hint),run_time=0.5)
        self.wait(3)
        answer=self.equation(r"\delta(x\cdot x^3)",r"=",r"\delta(x^4)",r"=",r"4x^4",y=0.9,size=58)
        answer[-1].set_color(GREEN)
        self.play(TransformMatchingTex(question,answer),run_time=1.5)
        self.play(FadeIn(self.label("Multiply → read the exponent → apply delta",-1.6,GREEN,27)))
        self.finish()
