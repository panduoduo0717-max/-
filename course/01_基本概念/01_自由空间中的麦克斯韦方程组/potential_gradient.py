from manim import *
import numpy as np


def potential_gradient(scene):
    """例 1.1.2：线性电位的斜率与电场分量同步变化。"""
    def label(s, size=22, color=WHITE):
        return Text(s, font='Microsoft YaHei', font_size=size, color=color)

    title = label('例 1.1.2：电位梯度与电场方向', 30, BLUE_B).to_edge(UP)
    equation = MathTex(r'\mathbf E=-\nabla\Phi\quad(1.1.28),\qquad E_z=-\frac{\partial\Phi}{\partial z}', font_size=33).next_to(title, DOWN, buff=.25)
    axes = Axes(x_range=[-2, 2, 1], y_range=[-2, 2, 1], x_length=4.5, y_length=3.2, tips=True, axis_config={'color': GREY_B, 'include_numbers': False}).shift(LEFT*3.2+DOWN*.3)
    axis_z = MathTex('z', font_size=26).next_to(axes.x_axis, RIGHT, buff=.05)
    axis_phi = MathTex(r'\Phi', font_size=26).next_to(axes.y_axis, UP, buff=.05)
    slope = ValueTracker(-.8)
    graph = always_redraw(lambda: axes.plot(lambda x: slope.get_value()*x, x_range=[-2, 2], color=YELLOW))
    plot_note = label('电位随位置的变化', 21, YELLOW).next_to(axes, DOWN, buff=.15)
    direction_line = Line([.45,-.6,0], [5.55,-.6,0], color=GREY_B)
    field = always_redraw(lambda: VGroup(*[
        Arrow([x,-.6,0], [x + .7 * (-slope.get_value()), -.6, 0], buff=0, color=BLUE_B,
              stroke_width=4, max_tip_length_to_length_ratio=.4)
        for x in np.linspace(1, 5, 5)
    ]) if abs(slope.get_value()) > .02 else VGroup())
    direction_title = label('蓝色箭头：电场方向与相对大小', 21, BLUE_B).move_to([3, .4, 0])
    state = always_redraw(lambda: label(
        '电位向 +z 降低，电场指向 +z' if slope.get_value() < -.02 else
        ('电位向 +z 升高，电场指向 −z' if slope.get_value() > .02 else '沿 z 电位相等，E_z 为零'),
        21).move_to([3, -1.55, 0]))
    explain = label('Φ 表示静电位，z 表示沿 z 轴的位置；此处电位只随 z 变化。', 21).to_edge(DOWN, buff=.23)
    scene.play(FadeIn(title), Write(equation), Create(axes), FadeIn(axis_z), FadeIn(axis_phi))
    scene.play(Create(graph), FadeIn(plot_note), Create(direction_line), FadeIn(direction_title), FadeIn(field), FadeIn(state), FadeIn(explain))
    scene.wait(5)
    scene.play(slope.animate.set_value(.8), run_time=6, rate_func=linear)
    scene.wait(5)
    scene.play(slope.animate.set_value(0), run_time=3, rate_func=linear)
    scene.wait(4)
    scene.play(*[FadeOut(m) for m in [title, equation, axes, axis_z, axis_phi, graph, plot_note, direction_line, direction_title, field, state, explain]])


class PotentialGradient(Scene):
    def construct(self):
        self.camera.background_color = '#101827'
        potential_gradient(self)
