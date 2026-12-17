from manim import *
import numpy as np


def cn(s,size=22,color=WHITE): return Text(s,font='Microsoft YaHei',font_size=size,color=color)


def divergence_box(scene):
    title=cn('图 1.1-10：由微元通量推导散度',30,BLUE_B).to_edge(UP)
    center=np.array([-3.,-.55,0]); box=Rectangle(width=2.6,height=2.2,color=WHITE).move_to(center)
    left,right=box.get_left(),box.get_right()
    neg=Arrow(left-RIGHT*.75,left,buff=0,color=YELLOW);pos=Arrow(right,right+RIGHT*1.15,buff=0,color=BLUE_B)
    dl=MathTex(r'D_x^-',font_size=25,color=YELLOW).next_to(neg,DOWN);dr=MathTex(r'D_x^+',font_size=25,color=BLUE_B).next_to(pos,DOWN)
    volume=MathTex(r'\Delta V=\Delta x\Delta y\Delta z',font_size=27).move_to([-3.,-2.4,0])
    e1=MathTex(r'\Phi_x=D_x^+\Delta y\Delta z-D_x^-\Delta y\Delta z',font_size=29).move_to([2.4,1.3,0])
    e2=MathTex(r'\frac{\Phi_x}{\Delta V}=\frac{D_x^+-D_x^-}{\Delta x}',font_size=31).move_to([2.4,.35,0])
    e3=MathTex(r'\nabla\!\cdot\mathbf D=\frac{\partial D_x}{\partial x}+\frac{\partial D_y}{\partial y}+\frac{\partial D_z}{\partial z}\quad(1.1.29)',font_size=28).move_to([2.35,-.65,0])
    e4=MathTex(r'\nabla\!\cdot\mathbf D=\lim_{\Delta V\to0}\frac{\iint_{\Delta S}\mathbf D\cdot d\mathbf S}{\Delta V}\quad(1.1.31)',font_size=27).move_to([2.35,-1.65,0])
    note=cn('Dₓ⁺、Dₓ⁻：正、负 x 面的电位移分量；外法向相反',20).to_edge(DOWN,buff=.15)
    scene.play(FadeIn(title),Create(box),FadeIn(volume),FadeIn(note));scene.play(GrowArrow(neg),GrowArrow(pos),FadeIn(dl),FadeIn(dr));scene.play(Write(e1));scene.wait(3);scene.play(Write(e2));scene.wait(3);scene.play(Write(e3));scene.wait(3);scene.play(Write(e4));scene.wait(5)
    scene.play(*[FadeOut(m) for m in [title,box,neg,pos,dl,dr,volume,e1,e2,e3,e4,note]])


def boundary_pillbox(scene):
    title=cn('图 1.1-11：由扁盒极限得到法向边界条件',30,BLUE_B).to_edge(UP)
    z=ValueTracker(1.15); cx=-3.3;cy=-.4; halfwidth=1.35
    interface=Line([cx-2,cy,0],[cx+2,cy,0],color=BLUE_B,stroke_width=5)
    box=always_redraw(lambda:Rectangle(width=2*halfwidth,height=2*z.get_value(),color=WHITE).move_to([cx,cy,0]))
    top=always_redraw(lambda:Arrow([cx,cy+z.get_value(),0],[cx,cy+z.get_value()+.75,0],buff=0,color=YELLOW))
    bottom=always_redraw(lambda:Arrow([cx,cy-z.get_value(),0],[cx,cy-z.get_value()-.75,0],buff=0,color=GREEN_B))
    charges=VGroup(*[MathTex('+',font_size=24,color=RED_B).move_to([cx+x,cy,0]) for x in [-.9,-.45,0,.45,.9]])
    labels=VGroup(cn('区域 1',21).move_to([-5.3,1.4,0]),cn('区域 2',21).move_to([-5.3,-2.1,0]),MathTex(r'\hat{\mathbf s}',font_size=24,color=YELLOW).move_to([-2.,1.4,0]))
    e1=MathTex(r'\iint_S\mathbf D\cdot d\mathbf S=\iiint_V\rho\,dV',font_size=30).move_to([2.5,1.4,0])
    e2=MathTex(r'(D_{1z}-D_{2z})\Delta S=\rho_s\Delta S',font_size=28).move_to([2.5,.55,0])
    e3=MathTex(r'D_{1z}-D_{2z}=\rho_s\quad(1.1.34)',font_size=30).move_to([2.5,-.3,0])
    e4=MathTex(r'\hat{\mathbf s}\cdot(\mathbf D_1-\mathbf D_2)=\rho_s\quad(1.1.35)',font_size=28).move_to([2.5,-1.15,0])
    note=cn('有限体电荷和侧面通量随厚度趋零；面电荷可保留',21).to_edge(DOWN,buff=.18)
    scene.play(FadeIn(title),Create(interface),Create(box),GrowArrow(top),GrowArrow(bottom),FadeIn(charges),FadeIn(labels),FadeIn(note),Write(e1))
    scene.play(z.animate.set_value(.16),run_time=4);scene.play(Write(e2));scene.wait(3);scene.play(Write(e3));scene.wait(3);scene.play(Write(e4));scene.wait(5)
    scene.play(*[FadeOut(m) for m in [title,interface,box,top,bottom,charges,labels,e1,e2,e3,e4,note]])


class FluxDerivation(Scene):
    def construct(self):
        self.camera.background_color='#101827'
        divergence_box(self)
        boundary_pillbox(self)
