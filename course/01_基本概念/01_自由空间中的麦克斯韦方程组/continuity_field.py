from manim import *
import numpy as np


def continuity_field(scene):
    """均匀电荷密度与向外电流的局部守恒示例。"""
    def label(s, size=21, color=WHITE):
        return Text(s, font='Microsoft YaHei', font_size=size, color=color)

    title=label('电荷连续性：流出电流与电荷减少',30,BLUE_B).to_edge(UP)
    eq=MathTex(r'\nabla\cdot\mathbf J=-\frac{\partial\rho}{\partial t}\quad(1.1.5)',font_size=33).next_to(title,DOWN,buff=.24)
    center=np.array([-3.15,-.35,0])
    box=Square(side_length=2.7,color=WHITE).move_to(center)
    time=ValueTracker(0)
    sites=[center+np.array([x,y,0]) for x in (-.9,-.45,0,.45,.9) for y in (-.9,-.45,0,.45,.9)]
    charges=always_redraw(lambda:VGroup(*[Dot(p,color=RED_B,radius=.09,fill_opacity=max(.15,1-.25*time.get_value())) for p in sites]))
    boundaries=[(RIGHT,UP), (LEFT,UP), (UP,RIGHT), (DOWN,RIGHT)]
    arrows=VGroup(*[Arrow(center+1.35*n+offset*tan,center+1.85*n+offset*tan,buff=0,color=BLUE_B,stroke_width=3) for n,tan in boundaries for offset in (-.7,0,.7)])
    carriers=always_redraw(lambda:VGroup(*[Dot(center+(1.35+.5*((time.get_value()*1.5)%1))*n+offset*tan,color=YELLOW,radius=.045) for n,tan in boundaries for offset in (-.7,0,.7)]))
    volume_label=label('固定体积 V 的截面',20).move_to([-3.15,-2.65,0])
    currents=label('蓝箭头：电流方向；黄点：电荷流出',19,BLUE_B).move_to([2.55,1.4,0])
    lines=VGroup(
        MathTex(r'\mathbf J=\alpha(x\hat{\mathbf x}+y\hat{\mathbf y})',font_size=27),
        MathTex(r'\nabla\cdot\mathbf J=\alpha+\alpha=2\alpha',font_size=27),
        MathTex(r'\rho(t)=\rho_0-2\alpha t',font_size=29),
        MathTex(r'\frac{\partial\rho}{\partial t}=-2\alpha',font_size=29),
    ).arrange(DOWN,buff=.3).move_to([2.55,-.2,0])
    note=label('归一化示意：ρ₀ = 1，α = 1/8；红点深浅表示电荷密度',20).to_edge(DOWN,buff=.18)
    scene.play(FadeIn(title),Write(eq),Create(box),FadeIn(charges),FadeIn(volume_label),FadeIn(currents),FadeIn(note))
    scene.play(LaggedStart(*[GrowArrow(a) for a in arrows],lag_ratio=.08),Write(lines[0]),Write(lines[1]),run_time=3)
    scene.play(Write(lines[2]),Write(lines[3]),FadeIn(carriers),time.animate.set_value(3),run_time=7,rate_func=linear)
    scene.wait(6)
    scene.play(*[FadeOut(m) for m in [title,eq,box,charges,volume_label,currents,note,arrows,carriers,lines]])


class ContinuityField(Scene):
    def construct(self):
        self.camera.background_color='#101827'
        continuity_field(self)
