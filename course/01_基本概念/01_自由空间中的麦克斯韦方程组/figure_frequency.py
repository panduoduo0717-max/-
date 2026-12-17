from manim import *
import numpy as np


def frequency_figure(scene, spatial=False):
    """教材图 1.1-2/4：纵轴是时间/位置，横向位移表示电场。"""
    text = lambda s, size=24: Text(s, font="Microsoft YaHei", font_size=size)
    title = text("图 1.1-4：不同空间频率下的电场分布" if spatial else "图 1.1-2：不同时间频率下的电场变化", 30).to_edge(UP)
    param = ValueTracker(0)
    objects = VGroup(title)
    colors = [BLUE_B, YELLOW, GREEN_B]
    for i, n in enumerate((1, 2, 3)):
        cx = -4.1 + 4.1*i
        base = np.array([cx, -2.0, 0])
        ylen, amp = 3.35, .92
        vertical = Arrow(base, base+UP*(ylen+.25), buff=0, color=GREY_B, stroke_width=2)
        horizontal = Arrow(base+LEFT*1.15, base+RIGHT*1.2, buff=0, color=GREY_B, stroke_width=2)
        label = MathTex((r"z" if spatial else r"t"), font_size=25).next_to(vertical, UP, buff=.05)
        bracket = DoubleArrow(base+RIGHT*1.28, base+RIGHT*1.28+UP*ylen, buff=0, color=GREY_B, stroke_width=2, max_tip_length_to_length_ratio=.06)
        duration = MathTex(r"1\,\mathrm{m}" if spatial else r"1\,\mathrm{s}", font_size=21).next_to(bracket, RIGHT, buff=.06)
        expression = MathTex((r"k=%dK_0" if spatial else r"\omega=%d\omega_0") % n, font_size=27, color=colors[i]).move_to([cx,-2.75,0])
        # ValueTracker controls a progressively traced curve and the local field vector.
        def curve(n=n, base=base, col=colors[i]):
            end=max(.0001, param.get_value())
            return ParametricFunction(lambda u: base + RIGHT*(amp*np.cos(TAU*n*u)) + UP*(ylen*u), t_range=[0,end], color=col, stroke_width=4)
        def vector(n=n, base=base, col=colors[i]):
            u=param.get_value(); value=amp*np.cos(TAU*n*u)
            start=base+UP*(ylen*u)
            # A dot avoids a zero-length arrow at each zero crossing.
            return Arrow(start, start+RIGHT*value, buff=0, color=col, stroke_width=5, max_tip_length_to_length_ratio=.35) if abs(value)>.03 else Dot(start, color=col, radius=.04)
        trace=always_redraw(curve); arrow=always_redraw(vector)
        objects.add(vertical,horizontal,label,bracket,duration,expression,trace,arrow)
    note=text("纵轴：位置 z；横向箭头：Eₓ；1 m 内分别有 1、2、3 个周期" if spatial else "纵轴：时间 t；横向箭头：Eₓ；1 s 内分别有 1、2、3 个周期", 22).to_edge(DOWN, buff=.2)
    objects.add(note)
    scene.play(FadeIn(objects), run_time=1)
    scene.play(param.animate.set_value(1), run_time=9, rate_func=linear)
    scene.wait(4)
    scene.play(FadeOut(objects))


def phase_figure(scene, spatial=False):
    """图 1.1-1/3：纵向相位坐标与横向电场同步显示。"""
    label = "图 1.1-3：固定时刻的空间分布" if spatial else "图 1.1-1：固定位置的时间变化"
    title = Text(label, font="Microsoft YaHei", font_size=30).to_edge(UP)
    base = np.array([-2., -2.5, 0]); height=4.3; amp=1.1
    v = Arrow(base, base+UP*(height+.2), buff=0, color=GREY_B)
    h = Arrow(base+LEFT*1.4, base+RIGHT*1.45, buff=0, color=GREY_B)
    axis_label = MathTex(r"kz" if spatial else r"\omega t", font_size=28).next_to(v, UP, buff=.1)
    value=ValueTracker(0)
    curve=always_redraw(lambda: ParametricFunction(lambda u:base+RIGHT*amp*np.cos(4*PI*u)+UP*height*u, t_range=[0,max(value.get_value(),.0001)], color=BLUE_B))
    def field():
        u=value.get_value(); x=amp*np.cos(4*PI*u); start=base+UP*height*u
        return Arrow(start,start+RIGHT*x,buff=0,color=YELLOW,stroke_width=5) if abs(x)>.03 else Dot(start,color=YELLOW,radius=.04)
    arrow=always_redraw(field)
    marks=VGroup()
    for i, name in enumerate((r"\pi",r"2\pi",r"3\pi"),start=1):
        y=base[1]+height*i/4
        marks.add(Line([-2.1,y,0],[-1.9,y,0],color=WHITE), MathTex(name,font_size=24).next_to(np.array([-2.1,y,0]),LEFT,buff=.12))
    equation=MathTex(r"E_x(z,0)=E_0\cos kz" if spatial else r"E_x(0,t)=E_0\cos\omega t",font_size=32).move_to([2.6,1.,0])
    repeat=MathTex(r"k\lambda=2\pi\Rightarrow k=2\pi/\lambda\quad(1.1.21)" if spatial else r"\omega T=2\pi,\quad f=\frac{1}{T}=\frac{\omega}{2\pi}\quad(1.1.20)",font_size=28).move_to([2.6,-.1,0])
    note=Text("相位每增加 2π，电场重复一次",font="Microsoft YaHei",font_size=24).move_to([2.6,-1.,0])
    objects=VGroup(title,v,h,axis_label,curve,arrow,marks,equation,repeat,note)
    scene.play(FadeIn(objects)); scene.play(value.animate.set_value(1),run_time=9,rate_func=linear); scene.wait(4); scene.play(FadeOut(objects))


class FrequencyFigures(Scene):
    def construct(self):
        self.camera.background_color = "#101827"
        phase_figure(self)
        frequency_figure(self)
        phase_figure(self, spatial=True)
        frequency_figure(self, spatial=True)
