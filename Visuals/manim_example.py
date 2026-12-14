"""مشهد Manim جاهز للتعديل.

التشغيل (جودة معاينة سريعة):
    manim -pql manim_example.py TitleCard

لجودة عالية 1080p:
    manim -pqh manim_example.py TitleCard
"""
from manim import *


class TitleCard(Scene):
    def construct(self):
        title = Text("الخلافة الراشدة", font_size=64)
        line = Line(LEFT * 3, RIGHT * 3, color=YELLOW)
        line.next_to(title, DOWN, buff=0.4)

        self.play(Write(title), run_time=1.5)
        self.play(Create(line), run_time=1)
        self.wait(1.5)
        self.play(FadeOut(title), FadeOut(line))


class Steps(Scene):
    """ثلاث نقاط تظهر واحدة ورا التانية."""

    def construct(self):
        items = VGroup(
            *[Text(f"نقطة {i}", font_size=44) for i in range(1, 4)]
        ).arrange(DOWN, buff=0.6)

        for item in items:
            self.play(FadeIn(item, shift=UP * 0.3), run_time=0.8)

        self.wait(2)
