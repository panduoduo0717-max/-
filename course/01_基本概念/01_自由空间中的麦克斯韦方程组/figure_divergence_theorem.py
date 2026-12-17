from manim import *
import numpy as np


def divergence_theorem(scene):
    def text(s,size=23,color=WHITE):
        return Text(s,font='Microsoft YaHei',font_size=size,color=color)
    heading=text('图 1.1-12：散度定理与相邻体元',30,BLUE_B).to_edge(UP)
    center=LEFT*3+DOWN*.1
    cell1=Rectangle(width=2,height=2,color=BLUE_B,fill_opacity=.1).move_to(center+LEFT)
    cell2=Rectangle(width=2,height=2,color=BLUE_B,fill_opacity=.1).move_to(center+RIGHT)
    shared=Line(center+DOWN,center+UP,color=WHITE,stroke_width=4)
    field=Arrow(center+LEFT*.75,center+RIGHT*.75,buff=0,color=BLUE_B,stroke_width=6)
    n1=Arrow(center+UP*.5,center+RIGHT*.65+UP*.5,buff=0,color=YELLOW)
    n2=Arrow(center+DOWN*.5,center+LEFT*.65+DOWN*.5,buff=0,color=GREEN)
    lab1=MathTex(r'\hat{\mathbf n}_1',font_size=23,color=YELLOW).next_to(n1,UP,buff=.05)
    lab2=MathTex(r'\hat{\mathbf n}_2=-\hat{\mathbf n}_1',font_size=23,color=GREEN).next_to(n2,DOWN,buff=.05)
    fieldlab=MathTex(r'\mathbf D',font_size=24,color=BLUE_B).next_to(field,DOWN,buff=.06)
    notes=text('同一公共面，两体元的外法向相反',21).move_to([2.8,1.25,0])
    equations=[MathTex(s,font_size=28).move_to([2.8,y,0]) for s,y in [
       (r'\mathbf D\cdot\hat{\mathbf n}_1\,\Delta S+\mathbf D\cdot\hat{\mathbf n}_2\,\Delta S=0',.45),
       (r'\sum_i(\nabla\cdot\mathbf D)_i\Delta V_i\to\iint_S\mathbf D\cdot d\mathbf S',-.35),
       (r'\iiint_V \nabla\cdot\mathbf D\,dV=\iint_S\mathbf D\cdot d\mathbf S\quad(1.1.40)',-1.25)]]
    for eq in equations:
        if eq.width>6: eq.scale_to_fit_width(6)
    bottom=text('体积 V 内公共面的通量抵消，只留下外边界 S',22).to_edge(DOWN)
    scene.play(FadeIn(heading),Create(cell1),Create(cell2),Create(shared),FadeIn(notes),FadeIn(bottom))
    scene.play(GrowArrow(field),FadeIn(fieldlab),GrowArrow(n1),GrowArrow(n2),FadeIn(lab1),FadeIn(lab2)); scene.wait(2)
    scene.play(Write(equations[0]),Indicate(shared),run_time=2)
    scene.play(FadeOut(n1),FadeOut(n2),FadeOut(lab1),FadeOut(lab2),FadeOut(shared),Write(equations[1]),run_time=2)
    scene.play(Write(equations[2]),run_time=2); scene.wait(6)
    scene.play(*[FadeOut(m) for m in list(scene.mobjects)])

class DivergenceTheorem(Scene):
    def construct(self):
        self.camera.background_color='#101827'
        divergence_theorem(self)
