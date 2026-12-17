from manim import *
import numpy as np


def divergence_theorem(scene):
    def text(s,size=23,color=WHITE):
        return Text(s,font='Microsoft YaHei',font_size=size,color=color)
    heading=text('图 1.1-12：散度定理与相邻体元',30,BLUE_B).to_edge(UP)
    center=LEFT*3.3+DOWN*.25
    dx=RIGHT*1.25
    dy=np.array([.52,.36,0])
    dz=UP*1.0
    def cell(at, color):
        front=[at, at+dx, at+dx+dz, at+dz]
        back=[p+dy for p in front]
        return VGroup(Polygon(*front,color=color,fill_opacity=.13,stroke_width=2),
                      Polygon(*back,color=color,stroke_width=1.5),
                      *[Line(a,b,color=color,stroke_width=1.5) for a,b in zip(front,back)])
    origin=center-dx-dy/2-dz/2
    cell1=cell(origin,BLUE_B)
    cell2=cell(origin+dx,TEAL_B)
    other_cells=VGroup(*[cell(origin+offset,GREY_B) for offset in (-dx,dx*2,dy,-dy,dz,-dz)])
    shared=Polygon(origin+dx,origin+dx+dy,origin+dx+dy+dz,origin+dx+dz,
                   color=WHITE,fill_color=YELLOW,fill_opacity=.35,stroke_width=2)
    contour=VMobject(color=BLUE_B,stroke_width=3).set_points_smoothly([
        center+np.array([x,y,0]) for x,y in
        [(-2.7,-.25),(-2.15,1.55),(-.95,1.9),(1.45,1.7),(2.65,.6),
         (2.74,-.75),(1.3,-1.7),(-.4,-1.91),(-2.02,-1.68),(-2.7,-.25)]
    ])
    volume_label=MathTex('V',font_size=24).move_to(center+LEFT*1.64+UP*1.08)
    surface_label=MathTex('S',font_size=25,color=BLUE_B).next_to(contour,DOWN,buff=.15)
    field=Arrow(center+LEFT*.8,center+RIGHT*.8,buff=0,color=BLUE_B,stroke_width=5)
    n1=Arrow(center+UP*.25,center+RIGHT*.65+UP*.25,buff=0,color=YELLOW)
    n2=Arrow(center+DOWN*.23,center+LEFT*.65+DOWN*.23,buff=0,color=GREEN)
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
    scene.play(FadeIn(heading),Create(contour),FadeIn(volume_label),FadeIn(surface_label))
    scene.play(FadeIn(other_cells),Create(cell1),Create(cell2),FadeIn(shared),FadeIn(notes),FadeIn(bottom))
    scene.play(GrowArrow(field),FadeIn(fieldlab),GrowArrow(n1),GrowArrow(n2),FadeIn(lab1),FadeIn(lab2)); scene.wait(2)
    scene.play(Write(equations[0]),Indicate(shared),run_time=2)
    scene.play(FadeOut(n1),FadeOut(n2),FadeOut(lab1),FadeOut(lab2),FadeOut(shared),Write(equations[1]),run_time=2)
    boundary_arrows=VGroup(*[
        Arrow(center+np.array([x,y,0]),center+np.array([x+.27*np.sign(x),y+.39*np.sign(y),0]),
              color=YELLOW,buff=0,stroke_width=3)
        for x,y in [(-2.37,.78),(-1.55,1.7),(.3,1.8),(2.52,.85),(2.52,-.99),(.8,-1.79),(-1.38,-1.78)]])
    scene.play(FadeOut(field),FadeOut(fieldlab),FadeOut(other_cells),FadeOut(cell1),FadeOut(cell2),
               LaggedStart(*[GrowArrow(a) for a in boundary_arrows],lag_ratio=.18),Indicate(contour),run_time=3)
    scene.play(Write(equations[2]),run_time=2); scene.wait(6)
    scene.play(*[FadeOut(m) for m in list(scene.mobjects)])

class DivergenceTheorem(Scene):
    def construct(self):
        self.camera.background_color='#101827'
        divergence_theorem(self)
