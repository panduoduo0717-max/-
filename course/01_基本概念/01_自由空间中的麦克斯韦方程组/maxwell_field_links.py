from manim import *
import numpy as np


def label(content, size=23, color=WHITE):
    return Text(content, font='Microsoft YaHei', font_size=size, color=color)


def displacement_current(scene):
    title = label('安培定律：充放电时的位移电流', 30, BLUE_B).to_edge(UP)
    forms = [MathTex(s, font_size=33).move_to([0, 2.28, 0]) for s in (
        r'\nabla\times\mathbf H=\mathbf J+\partial_t\mathbf D\quad(1.1.1)',
        r'I=\frac{dQ}{dt}=A\frac{d D_n}{dt},\qquad D_n=\frac{Q}{A}'
    )]
    center = LEFT*3.65 + DOWN*.4
    direction = DOWN
    charge = ValueTracker(.2)
    rate = ValueTracker(0)
    plates = VGroup(*[Line(center + y*UP + LEFT*1.42, center + y*UP + RIGHT*1.42,
                           color=GREY_B, stroke_width=7) for y in (-.65, .65)])
    wires = VGroup(Line(center+UP*.65, center+UP*2, color=GREY_B),
                   Line(center+DOWN*.65, center+DOWN*2, color=GREY_B))
    marks = VGroup(*[label(sign, 22, color).move_to(center + x*RIGHT + y*UP)
                     for x in (-1.05, -.54, .54, 1.05)
                     for sign, color, y in (('+', RED_B, .83), ('−', BLUE_B, -.83))])
    marks.add_updater(lambda m: m.set_opacity(.18+.82*charge.get_value()))
    field = always_redraw(lambda: VGroup(*[
        Arrow(center+x*RIGHT+UP*.4,
              center+x*RIGHT+UP*.4+direction*(.94*charge.get_value()),
              color=BLUE_B, buff=0, stroke_width=4)
        for x in (-1, -.5, .5, 1)
    ]))
    current = always_redraw(lambda: VGroup(*[
        Arrow(center+y*UP+.22*UP*np.sign(rate.get_value()),
              center+y*UP+.22*DOWN*np.sign(rate.get_value()), buff=0, color=YELLOW)
        for y in (-1.4, 1.4)
    ]) if rate.get_value() else VGroup())
    # 两箭头是环形 H 在回路前后两侧的切向投影。
    loop = Ellipse(width=3.65, height=.45, color=GREY_B, stroke_width=1.6).move_to(center)
    circulation = always_redraw(lambda: VGroup(*[
        Arrow(center + y*UP + d*.74*LEFT, center + y*UP + d*.74*RIGHT,
              buff=0, color=GREEN_B, stroke_width=4)
        for y, d in ((.21, np.sign(rate.get_value())), (-.21, -np.sign(rate.get_value())))
    ]) if rate.get_value() else VGroup())
    notes = VGroup(label('圆形平行板，忽略边缘效应', 22),
                   label('蓝色 D：上正下负，板间向下', 22, BLUE_B),
                   label('黄色 I：导线里的传导电流', 22, YELLOW),
                   label('绿色 H：绕电流轴的磁场', 22, GREEN_B),
                   label('Q：上板电荷；A：极板面积', 22),
                   label('Dₙ：沿上板指向下板的分量', 22)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=.19).move_to([2.7, -.35, 0])
    footer = label('充电时 D 增大；放电时 D 减小，I 与 H 同时反向。', 22).to_edge(DOWN)
    scene.play(FadeIn(title), Write(forms[0]), Create(wires), Create(plates),
               FadeIn(marks), FadeIn(field), Create(loop), FadeIn(notes), FadeIn(footer))
    scene.play(TransformMatchingTex(forms[0], forms[1]), run_time=2)
    scene.add(current, circulation)
    rate.set_value(.2)
    scene.play(charge.animate.set_value(1), run_time=4, rate_func=linear)
    rate.set_value(0)
    scene.wait(2)
    rate.set_value(-.2)
    scene.play(charge.animate.set_value(.2), run_time=4, rate_func=linear)
    rate.set_value(0)
    scene.wait(2)
    marks.clear_updaters()
    scene.play(*[FadeOut(mob) for mob in list(scene.mobjects)])


def magnetic_flux_closure(scene):
    title = label('磁场的高斯定律：穿入与穿出的磁通相抵', 30, BLUE_B).to_edge(UP)
    equation = MathTex(r'\nabla\cdot\mathbf B=0\quad(1.1.4)',
                       font_size=34).move_to([0, 2.3, 0])
    center = LEFT*3.6 + DOWN*.6
    radius = ValueTracker(.85)
    surface = always_redraw(lambda: VGroup(
        Circle(radius=radius.get_value(), color=GREY_B),
        DashedVMobject(Ellipse(width=2*radius.get_value(), height=.6*radius.get_value(),
                              color=GREY_B))).move_to(center))
    # 示踪点沿稳恒均匀场的场线移动，穿过球面截面的两侧。
    progress = ValueTracker(0)
    lines = VGroup(*[Arrow(center + x*RIGHT + UP*1.65, center + x*RIGHT + DOWN*1.65,
                           color=BLUE_B, buff=0, stroke_width=2) for x in (-.46, 0, .46)])
    tracers = always_redraw(lambda: VGroup(*[
        Dot(center+x*RIGHT+(1.56-3.12*progress.get_value())*UP, color=BLUE_B, radius=.075)
        for x in (-.46, 0, .46)]))
    terms = MathTex(r'\iint_S\mathbf B\cdot d\mathbf S=BA_{\perp}-BA_{\perp}=0',
                    font_size=31).move_to([2.6,.7,0])
    notes = VGroup(label('灰色球面是闭合面 S', 22),
                   label('上半球穿入为负，下半球穿出为正', 22),
                   label('A⊥ 是每个半球在垂直于 B 的平面上的投影面积', 19)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=.23).move_to([2.75,-.65,0])
    footer = label('蓝点沿场线标示进入和离开闭合面的方向。', 22).to_edge(DOWN)
    scene.play(FadeIn(title), Write(equation), Create(lines), FadeIn(surface), FadeIn(notes), FadeIn(footer))
    scene.play(FadeIn(tracers), Write(terms))
    scene.play(progress.animate.set_value(1), radius.animate.set_value(1.22),
               run_time=6, rate_func=linear)
    scene.wait(4)
    scene.play(*[FadeOut(mob) for mob in list(scene.mobjects)])


def transverse_fields(scene):
    title = label('自由空间平面波：电场和磁场的方向', 30, BLUE_B).to_edge(UP)
    formula = MathTex(r'E_x=E_0\cos(kz-\omega t),\qquad H_y=\frac{k}{\omega\mu_0}E_x',
                      font_size=32).move_to([0, 2.24, 0])
    center = LEFT*4.75 + DOWN*.3
    ex, ey = UP, np.array([-.54, -.39, 0.])
    carrier = ValueTracker(0)
    axes = VGroup(Arrow(center, center+RIGHT*10, buff=0, color=GREY_B),
                  Arrow(center, center+ex*1.65, buff=0, color=BLUE_B),
                  Arrow(center, center+ey*1.9, buff=0, color=GREEN_B))
    labels = VGroup(*[MathTex(name, font_size=26, color=color).next_to(arrow.get_end(), side)
                      for name, color, arrow, side in zip(
                          ('z','x','y'), (GREY_B,BLUE_B,GREEN_B), axes, (RIGHT, UP, DOWN))])
    def fields():
        arrows = VGroup()
        for distance in np.linspace(1.2, 8.8, 10):
            amplitude = 1.24*np.cos(1.34*distance-carrier.get_value())
            if abs(amplitude) < .025:
                continue
            base = center + distance*RIGHT
            for direction, color in ((ex, BLUE_B), (ey, GREEN_B)):
                arrows.add(Arrow(base, base+amplitude*direction, buff=0, color=color,
                                 stroke_width=3, max_tip_length_to_length_ratio=.34))
        return arrows
    arrows = always_redraw(fields)
    notes = label('蓝色 E 沿 x，绿色 H 沿 y；两者同相，E×H 指向 +z。', 23).to_edge(DOWN)
    scene.play(FadeIn(title), Write(formula), Create(axes), FadeIn(labels), FadeIn(arrows), FadeIn(notes))
    scene.play(carrier.animate.set_value(TAU), run_time=8, rate_func=linear)
    scene.wait(3)
    scene.play(*[FadeOut(mob) for mob in list(scene.mobjects)])
