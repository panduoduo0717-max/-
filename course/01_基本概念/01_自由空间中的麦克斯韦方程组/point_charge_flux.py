from manim import *
import numpy as np


def point_charge_flux(scene):
    """例 1.1.9：球面面积与电位移的反平方变化共同保持通量。"""
    def text(s, size=22, color=WHITE):
        return Text(s, font='Microsoft YaHei', font_size=size, color=color)
    title=text('例 1.1.9：球面通量与点电荷电场',30,BLUE_B).to_edge(UP)
    center=np.array([-3.25,-.35,0])
    radius=ValueTracker(.8)
    charge=VGroup(Dot(center,radius=.14,color=RED_B),MathTex('+',font_size=25).move_to(center))
    sphere=always_redraw(lambda:VGroup(Circle(radius=radius.get_value(),color=WHITE),
        Ellipse(width=2*radius.get_value(),height=.56*radius.get_value(),color=GREY_B)).move_to(center))
    field=always_redraw(lambda:VGroup(*[Arrow(
        center+radius.get_value()*np.array([np.cos(a),np.sin(a),0]),
        center+(radius.get_value()+.48*(.8/radius.get_value())**2)*np.array([np.cos(a),np.sin(a),0]),
        buff=0,color=BLUE_B,stroke_width=3,max_tip_length_to_length_ratio=.5)
        for a in np.linspace(0,TAU,12,endpoint=False)]))
    radial=always_redraw(lambda:Arrow(center,center+radius.get_value()*RIGHT,buff=.03,color=YELLOW,stroke_width=3))
    rlabel=always_redraw(lambda:MathTex(r'r',font_size=26,color=YELLOW).next_to(radial,UP,buff=.07))
    qlabel=MathTex(r'q>0',font_size=25,color=RED_B).next_to(charge,DOWN,buff=.15)
    labels=VGroup(text('球面半径增大，面积按 r² 增长',21),
                  text('球面上的 D 大小按 1/r² 减小',21),
                  text('闭合面的总电通量始终等于 q',21)).arrange(DOWN,aligned_edge=LEFT,buff=.2).move_to([2.75,1.45,0])
    eq1=MathTex(r'\mathbf D=\epsilon_0\mathbf E=\hat{\mathbf r}\,\frac{q}{4\pi r^2}',font_size=30).move_to([2.75,.25,0])
    eq2=MathTex(r'\iint_S\mathbf D\cdot d\mathbf S=\frac{q}{4\pi r^2}(4\pi r^2)=q',font_size=27).move_to([2.75,-.65,0])
    eq3=MathTex(r'\mathbf E=\hat{\mathbf r}\frac{q}{4\pi\epsilon_0r^2}\quad(1.1.70)',font_size=30).move_to([2.75,-1.55,0])
    note=text('箭头表示电位移的方向和相对大小；电场本身不是物质流',20).to_edge(DOWN,buff=.15)
    scene.play(FadeIn(title),FadeIn(charge),FadeIn(qlabel),Create(sphere),GrowArrow(radial),FadeIn(rlabel),FadeIn(note))
    scene.play(FadeIn(field),FadeIn(labels),Write(eq1));scene.wait(2)
    scene.play(radius.animate.set_value(1.45),Write(eq2),run_time=6,rate_func=linear)
    scene.play(Write(eq3));scene.wait(6)
    scene.play(*[FadeOut(m) for m in [title,charge,qlabel,sphere,radial,rlabel,field,labels,eq1,eq2,eq3,note]])


class PointChargeFlux(Scene):
    def construct(self):
        self.camera.background_color='#101827'
        point_charge_flux(self)
