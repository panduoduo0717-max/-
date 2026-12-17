from manim import *
import numpy as np


def gauss_charge(scene):
    """例 1.1.3：比较闭合面的电通量与包围电荷的正负。"""
    text = lambda s, **kw: Text(s, font='Microsoft YaHei', **kw)
    title = text('例 1.1.3：电场的高斯定律', font_size=30, color=BLUE_B).to_edge(UP)
    forms = [MathTex(s, font_size=31).move_to([0, 2.2, 0]) for s in (
        r'\nabla\cdot\mathbf D=\rho\qquad(1.1.3)',
        r'\iint_S d\mathbf S\cdot\mathbf D=\iiint_V\nabla\cdot\mathbf D\,dV',
        r'\iint_S d\mathbf S\cdot\mathbf D=\iiint_V\rho\,dV=q\qquad(1.1.41)'
    )]
    center = np.array([-3.5, -.35, 0])
    radius = 1.25
    q = ValueTracker(1)
    sphere = Circle(radius=radius, color=GREY_B).move_to(center)
    equator = Ellipse(width=2*radius, height=.58, color=GREY_B).move_to(center)
    charge = always_redraw(lambda: Dot(center, radius=.14,
        color=RED if q.get_value() > .02 else BLUE if q.get_value() < -.02 else GREY_B))
    normals = VGroup(*[Arrow(center + radius*np.array([np.cos(a), np.sin(a), 0]),
        center + (radius+.32)*np.array([np.cos(a), np.sin(a), 0]),
        buff=0, color=GREY_B, stroke_width=2, max_tip_length_to_length_ratio=.5)
        for a in np.linspace(0, TAU, 8, endpoint=False)])
    def field_vectors():
        value = q.get_value()
        if abs(value) < .025:
            return VGroup()
        sign = np.sign(value)
        return VGroup(*[Arrow(center+(radius-.3*sign)*np.array([np.cos(a),np.sin(a),0]),
            center+(radius+.55*value-.3*sign)*np.array([np.cos(a),np.sin(a),0]),
            buff=0, color=YELLOW, stroke_width=4, max_tip_length_to_length_ratio=.45)
            for a in np.linspace(0, TAU, 8, endpoint=False)])
    field = always_redraw(field_vectors)
    desc = VGroup(text('球心为点电荷；q* > 0 为参考电荷', font_size=21),
                  text('灰色圆：闭合高斯球面的截面', font_size=21),
                  text('灰色箭头：面积元的外法向', font_size=21, color=GREY_B),
                  text('黄色箭头：球面上的电位移方向', font_size=21, color=YELLOW),
                  text('Φᴅ：净电通量；随参数 q 改变', font_size=21)).arrange(DOWN, aligned_edge=LEFT, buff=.18).move_to([2.4, -.15, 0])
    qlabel = MathTex(r'q/q_*=', font_size=29).move_to([.5, -2.2, 0])
    value = DecimalNumber(1, num_decimal_places=2, include_sign=True, font_size=29).next_to(qlabel, RIGHT, buff=.1)
    value.add_updater(lambda m: m.set_value(q.get_value()).next_to(qlabel, RIGHT, buff=.1))
    flux = MathTex(r'\Phi_D/q_*=q/q_*', font_size=29).move_to([4.0, -2.2, 0])
    footer = text('V：包围电荷的体积；S：边界；ρ：体电荷密度；q：总电荷', font_size=20).to_edge(DOWN)
    scene.play(FadeIn(title), Write(forms[0]), Create(sphere), Create(equator), FadeIn(normals), FadeIn(charge), FadeIn(field), FadeIn(desc), FadeIn(qlabel), FadeIn(value), FadeIn(flux), FadeIn(footer))
    scene.play(TransformMatchingTex(forms[0], forms[1]), run_time=2)
    scene.wait(2)
    scene.play(TransformMatchingTex(forms[1], forms[2]), run_time=2)
    scene.play(q.animate.set_value(-1), run_time=6, rate_func=linear)
    scene.wait(3)
    value.clear_updaters()
    scene.play(*[FadeOut(m) for m in list(scene.mobjects)])


class GaussChargePreview(Scene):
    def construct(self):
        self.camera.background_color = '#101827'
        gauss_charge(self)
