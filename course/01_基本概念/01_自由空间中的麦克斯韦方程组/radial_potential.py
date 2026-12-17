from manim import *
import numpy as np


def radial_potential(scene):
    """例 1.1.8：把径向电位曲线、负梯度与场矢量相连接。"""
    text = lambda s, **kw: Text(s, font='Microsoft YaHei', **kw)
    title = text('例 1.1.8：径向电位与静电场', font_size=30, color=BLUE_B).to_edge(UP)
    forms = [MathTex(s, font_size=29).move_to([0, 2.3, 0]) for s in (
        r'\Phi(r)=\frac Cr,\qquad r=\sqrt{x^2+y^2+z^2}',
        r'\frac{\partial\Phi}{\partial r}=-\frac C{r^2},\qquad\nabla\Phi=\hat{\mathbf r}\frac{\partial\Phi}{\partial r}',
        r'\mathbf E=-\nabla\Phi=\hat{\mathbf r}\frac C{r^2}'
    )]
    axes = Axes(x_range=[.5, 3.1, .5], y_range=[0, 2.1, .5], x_length=5.2,
                y_length=3.1, tips=False, axis_config={'color': GREY_B}).move_to([-3.2, -.25, 0])
    curve = axes.plot(lambda r: 1 / r, x_range=[.5, 3], color=BLUE_B)
    r = ValueTracker(.75)
    dot = always_redraw(lambda: Dot(axes.c2p(r.get_value(), 1 / r.get_value()), color=YELLOW))
    tangent = always_redraw(lambda: Line(
        axes.c2p(max(.5, r.get_value() - .35), 1/r.get_value() - (max(.5, r.get_value() - .35)-r.get_value())/r.get_value()**2),
        axes.c2p(min(3., r.get_value() + .35), 1/r.get_value() - (min(3., r.get_value() + .35)-r.get_value())/r.get_value()**2),
        color=YELLOW, stroke_width=3))
    origin = np.array([1.35, -.35, 0])
    axis = Arrow(origin, origin + RIGHT*4.0, buff=0, color=GREY_B)
    charge = VGroup(Dot(origin, radius=.12, color=RED), text('+', font_size=20).move_to(origin))
    point = always_redraw(lambda: Dot(origin + RIGHT*r.get_value(), color=YELLOW))
    connector = always_redraw(lambda: DashedLine(origin + RIGHT*r.get_value(),
        origin + RIGHT*r.get_value() + UP*.42, color=YELLOW, stroke_width=2))
    field = always_redraw(lambda: Arrow(origin + RIGHT*r.get_value() + UP*.42,
        origin + RIGHT*(r.get_value() + 1.4*(.75/r.get_value())**2) + UP*.42, buff=0,
        color=BLUE_B, stroke_width=5, max_tip_length_to_length_ratio=.5))
    notes = VGroup(text('示例取 C > 0，观察点在 +r 方向', font_size=20),
                   text('黄线：电位曲线在观察点的切线', font_size=20, color=YELLOW),
                   text('蓝箭头：电场指向电位降低的方向', font_size=20, color=BLUE_B),
                   text('r 增大时，电位和电场强度均减小', font_size=20)).arrange(DOWN, aligned_edge=LEFT, buff=.19).move_to([3.4, -1.75, 0])
    labels = VGroup(MathTex(r'r', font_size=25).next_to(axes, RIGHT, buff=.05),
                    MathTex(r'\Phi/C', font_size=25).next_to(axes, UP, buff=.05),
                    MathTex(r'\hat{\mathbf r}', font_size=25).next_to(axis, RIGHT, buff=.05))
    footer = text('r：距原点的距离（r > 0）；C：常数；r̂：径向单位矢量', font_size=20).to_edge(DOWN)
    scene.play(FadeIn(title), Write(forms[0]), Create(axes), Create(curve), Create(axis),
               FadeIn(labels), FadeIn(charge), FadeIn(dot), FadeIn(tangent), FadeIn(point), FadeIn(connector), FadeIn(field), FadeIn(notes), FadeIn(footer))
    scene.wait(2)
    scene.play(TransformMatchingTex(forms[0], forms[1]), run_time=2)
    scene.wait(2)
    scene.play(TransformMatchingTex(forms[1], forms[2]), run_time=2)
    scene.play(r.animate.set_value(2.5), run_time=7, rate_func=linear)
    scene.wait(3)
    scene.play(*[FadeOut(m) for m in list(scene.mobjects)])


class RadialPotentialPreview(Scene):
    def construct(self):
        self.camera.background_color = '#101827'
        radial_potential(self)
