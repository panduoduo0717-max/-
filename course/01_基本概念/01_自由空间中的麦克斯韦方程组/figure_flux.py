from manim import *
import numpy as np


def cn(s,size=22,color=WHITE): return Text(s,font='Microsoft YaHei',font_size=size,color=color)


def divergence_box(scene):
    """图 1.1-10：六个面逐对贡献通量，再取体积极限。"""
    title=cn('图 1.1-10：由微元通量推导散度',30,BLUE_B).to_edge(UP)
    origin=np.array([-3.55,-.4,0])
    basis=[np.array([-.72,-.44,0]),np.array([1.05,0,0]),np.array([0,1.02,0])]
    def point(x,y,z): return origin+x*basis[0]+y*basis[1]+z*basis[2]
    corners={(x,y,z):point(x,y,z) for x in (-1,1) for y in (-1,1) for z in (-1,1)}
    edges=VGroup(*[Line(corners[k],corners[tuple(-v if j==i else v for j,v in enumerate(k))],color=WHITE,stroke_width=2)
                   for k in corners for i in range(3) if k[i]==-1])
    labels=VGroup(MathTex(r'\Delta x',font_size=24).move_to(point(0,1,-1)+RIGHT*.22+DOWN*.12),
                  MathTex(r'\Delta y',font_size=24).move_to(point(1,0,-1)+DOWN*.25),
                  MathTex(r'\Delta z',font_size=24).move_to(point(-1,1,0)+RIGHT*.3),
                  MathTex(r'(x_0,y_0,z_0)',font_size=24).move_to(origin+UP*.22))
    volume=MathTex(r'\Delta V=\Delta x\Delta y\Delta z',font_size=27).move_to([-3.35,-2.65,0])
    expressions=[
      (r'\Phi_x=(D_x^+-D_x^-)\Delta y\Delta z',r'\frac{\Phi_x}{\Delta V}=\frac{D_x^+-D_x^-}{\Delta x}', 'x'),
      (r'\Phi_y=(D_y^+-D_y^-)\Delta z\Delta x',r'\frac{\Phi_y}{\Delta V}=\frac{D_y^+-D_y^-}{\Delta y}', 'y'),
      (r'\Phi_z=(D_z^+-D_z^-)\Delta x\Delta y',r'\frac{\Phi_z}{\Delta V}=\frac{D_z^+-D_z^-}{\Delta z}', 'z')]
    note=cn('相对面外法向相反；Dᵢ⁺、Dᵢ⁻ 是两面上的场分量',20).to_edge(DOWN,buff=.14)
    scene.play(FadeIn(title),Create(edges),FadeIn(labels),FadeIn(volume),FadeIn(note))
    current_eq=VGroup()
    for axis,(flux,ratio,name) in enumerate(expressions):
        other=[i for i in range(3) if i!=axis]
        def face(sign,color):
            vertices=[]
            for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]:
                coord=[0,0,0]; coord[axis]=sign; coord[other[0]]=u; coord[other[1]]=v
                vertices.append(point(*coord))
            return Polygon(*vertices,color=color,fill_opacity=.28,stroke_width=2)
        faces=VGroup(face(-1,YELLOW),face(1,BLUE_B))
        unit=basis[axis]/np.linalg.norm(basis[axis]); negcenter=origin-basis[axis]; poscenter=origin+basis[axis]
        arrows=VGroup(Arrow(negcenter-.65*unit,negcenter+.15*unit,buff=0,color=YELLOW,stroke_width=4),
                      Arrow(poscenter-.12*unit,poscenter+.95*unit,buff=0,color=BLUE_B,stroke_width=4))
        terms=VGroup(MathTex('D_'+name+'^-',font_size=24,color=YELLOW).next_to(arrows[0],DOWN,buff=.06),
                     MathTex('D_'+name+'^+',font_size=24,color=BLUE_B).next_to(arrows[1],UP,buff=.06))
        eq=VGroup(MathTex(flux,font_size=27),MathTex(ratio,font_size=29)).arrange(DOWN,buff=.5).move_to([2.45,.8,0])
        if eq.width>7.0: eq.scale_to_fit_width(7.0)
        scene.play(FadeOut(current_eq),FadeIn(faces),GrowArrow(arrows[0]),GrowArrow(arrows[1]),FadeIn(terms))
        scene.play(Write(eq[0]));scene.wait(2);scene.play(Write(eq[1]));scene.wait(3)
        scene.play(FadeOut(faces),FadeOut(arrows),FadeOut(terms));current_eq=eq
    e0=MathTex(r'\nabla\!\cdot\mathbf D=\lim_{\Delta V\to0}\frac{\Phi_x+\Phi_y+\Phi_z}{\Delta V}\quad(1.1.30)',font_size=27).move_to([2.35,1.45,0])
    e3=MathTex(r'\nabla\!\cdot\mathbf D=\frac{\partial D_x}{\partial x}+\frac{\partial D_y}{\partial y}+\frac{\partial D_z}{\partial z}\quad(1.1.29)',font_size=27).move_to([2.35,.25,0])
    e4=MathTex(r'\nabla\!\cdot\mathbf D=\lim_{\Delta V\to0}\frac{\iint_{\Delta S}\mathbf D\cdot d\mathbf S}{\Delta V}\quad(1.1.31)',font_size=27).move_to([2.35,-.65,0])
    scene.play(FadeOut(current_eq),Write(e0));scene.wait(3);scene.play(Write(e3));scene.wait(3);scene.play(Write(e4));scene.wait(5)
    scene.play(*[FadeOut(m) for m in [title,edges,labels,volume,e0,e3,e4,note]])


def boundary_pillbox(scene):
    title=cn('图 1.1-11：由扁盒极限得到法向边界条件',30,BLUE_B).to_edge(UP)
    z=ValueTracker(1.15); cx=-3.3;cy=-.4; halfwidth=1.35
    interface=Line([cx-2,cy,0],[cx+2,cy,0],color=BLUE_B,stroke_width=5)
    box=always_redraw(lambda:Rectangle(width=2*halfwidth,height=2*z.get_value(),color=WHITE).move_to([cx,cy,0]))
    top=always_redraw(lambda:Arrow([cx,cy+z.get_value(),0],[cx,cy+z.get_value()+.75,0],buff=0,color=YELLOW))
    bottom=always_redraw(lambda:Arrow([cx,cy-z.get_value(),0],[cx,cy-z.get_value()-.75,0],buff=0,color=GREEN_B))
    charges=VGroup(*[MathTex('+',font_size=24,color=RED_B).move_to([cx+x,cy,0]) for x in [-.9,-.45,0,.45,.9]])
    labels=VGroup(cn('区域 1',21).move_to([-5.3,1.4,0]),cn('区域 2',21).move_to([-5.3,-2.1,0]),MathTex(r'\hat{\mathbf s}',font_size=24,color=YELLOW).move_to([-2.,1.4,0]))
    d1=Arrow([cx+.95,cy+.1,0],[cx+.95,cy+1.05,0],buff=0,color=BLUE_B)
    d2=Arrow([cx+.95,cy-.1,0],[cx+.95,cy-.8,0],buff=0,color=BLUE_B)
    dlabels=VGroup(MathTex(r'D_{1z}>0',font_size=23,color=BLUE_B).next_to(d1,RIGHT,buff=.08),MathTex(r'D_{2z}<0',font_size=23,color=BLUE_B).next_to(d2,RIGHT,buff=.08))
    e1=MathTex(r'\iint_S\mathbf D\cdot d\mathbf S=\iiint_V\rho\,dV',font_size=30).move_to([2.5,1.4,0])
    e2=MathTex(r'(D_{1z}-D_{2z})\Delta S=\rho_s\Delta S',font_size=28).move_to([2.5,.55,0])
    e3=MathTex(r'D_{1z}-D_{2z}=\rho_s\quad(1.1.34)',font_size=30).move_to([2.5,-.3,0])
    e4=MathTex(r'\hat{\mathbf s}\cdot(\mathbf D_1-\mathbf D_2)=\rho_s\quad(1.1.35)',font_size=28).move_to([2.5,-1.15,0])
    note=cn('有限体电荷和侧面通量随厚度趋零；面电荷可保留',21).to_edge(DOWN,buff=.18)
    scene.play(FadeIn(title),Create(interface),Create(box),GrowArrow(top),GrowArrow(bottom),FadeIn(charges),FadeIn(labels),FadeIn(note),Write(e1))
    scene.play(GrowArrow(d1),GrowArrow(d2),FadeIn(dlabels))
    scene.play(z.animate.set_value(.16),run_time=4);scene.play(Write(e2));scene.wait(3);scene.play(Write(e3));scene.wait(3);scene.play(Write(e4));scene.wait(5)
    scene.play(*[FadeOut(m) for m in [title,interface,box,top,bottom,charges,labels,d1,d2,dlabels,e1,e2,e3,e4,note]])


def boundary_strip(scene):
    """图 1.1-17：沿跨界面带状面取极限，联动切向场及面电流。"""
    title=cn('图 1.1-17：带状积分与切向边界条件',30,BLUE_B).to_edge(UP)
    cx,cy=-3.2,-.3
    height=ValueTracker(1.4)
    interface=Line([cx-2,cy,0],[cx+2,cy,0],color=GREY_B,stroke_width=4)
    loop=always_redraw(lambda:Rectangle(width=2.9,height=height.get_value(),color=YELLOW).move_to([cx,cy,0]))
    top=always_redraw(lambda:Arrow([cx-.9,cy+height.get_value()/2,0],[cx+.9,cy+height.get_value()/2,0],buff=0,color=YELLOW,stroke_width=3))
    bottom=always_redraw(lambda:Arrow([cx+.9,cy-height.get_value()/2,0],[cx-.9,cy-height.get_value()/2,0],buff=0,color=YELLOW,stroke_width=3))
    normal=Arrow([cx-1.75,cy-.65,0],[cx-1.75,cy+.65,0],buff=0,color=GREEN_B)
    labels=VGroup(cn('区域 1',20).move_to([-5.55,1.35,0]),cn('区域 2',20).move_to([-5.55,-1.8,0]),MathTex(r'\hat{\mathbf n}',font_size=24,color=GREEN_B).next_to(normal,LEFT),MathTex(r'\delta',font_size=26,color=YELLOW).move_to([-1.45,cy+.45,0]))
    h1=Arrow([-3.9,1.25,0],[-2.1,1.25,0],buff=0,color=BLUE_B)
    h2=Arrow([-3.9,-1.85,0],[-3.0,-1.85,0],buff=0,color=BLUE_B)
    hlabs=VGroup(MathTex(r'H_{1x}',font_size=25,color=BLUE_B).next_to(h1,UP),MathTex(r'H_{2x}',font_size=25,color=BLUE_B).next_to(h2,DOWN))
    e1field=Arrow([-3.9,1.25,0],[-2.55,1.25,0],buff=0,color=GREEN_B)
    e2field=Arrow([-3.9,-1.85,0],[-2.55,-1.85,0],buff=0,color=GREEN_B)
    elabs=VGroup(MathTex(r'E_{1x}',font_size=25,color=GREEN_B).next_to(e1field,UP),MathTex(r'E_{2x}',font_size=25,color=GREEN_B).next_to(e2field,DOWN))
    current=VGroup(*[VGroup(Circle(radius=.1,color=RED_B),Cross(stroke_color=RED_B,stroke_width=2).scale(.075)).move_to([cx+x,cy,0]) for x in [-1,-.5,0,.5,1]])
    current_label=MathTex(r'J_{sy}\;\otimes',font_size=25,color=RED_B).move_to([-1.45,-1.05,0])
    eq1=MathTex(r'\oint_C\mathbf H\cdot d\mathbf l=\iint_S(\mathbf J+\partial_t\mathbf D)\cdot d\mathbf S',font_size=27).move_to([2.65,1.35,0])
    eq2=MathTex(r'(H_{1x}-H_{2x})\Delta l\longrightarrow J_{sy}\Delta l',font_size=28).move_to([2.65,.45,0])
    eq3=MathTex(r'\hat{\mathbf n}\times(\mathbf H_1-\mathbf H_2)=\mathbf J_s\quad(1.1.49)',font_size=28).move_to([2.65,-.45,0])
    eq4=MathTex(r'\hat{\mathbf n}\times(\mathbf E_1-\mathbf E_2)=0\quad(1.1.53)',font_size=28).move_to([2.65,-1.35,0])
    note=cn('n 指向区域 1；⊗ 表示面电流垂直画面向里',21).to_edge(DOWN,buff=.15)
    scene.play(FadeIn(title),Create(interface),Create(loop),GrowArrow(top),GrowArrow(bottom),GrowArrow(normal),FadeIn(labels),FadeIn(note),Write(eq1))
    scene.play(GrowArrow(h1),GrowArrow(h2),FadeIn(hlabs),FadeIn(current),FadeIn(current_label))
    scene.play(height.animate.set_value(.15),run_time=4)
    scene.play(Write(eq2));scene.wait(3);scene.play(Write(eq3));scene.wait(3)
    scene.play(FadeOut(h1),FadeOut(h2),FadeOut(hlabs),FadeIn(e1field),FadeIn(e2field),FadeIn(elabs),Write(eq4));scene.wait(5)
    scene.play(*[FadeOut(m) for m in [title,interface,loop,top,bottom,normal,labels,e1field,e2field,elabs,current,current_label,eq1,eq2,eq3,eq4,note]])


class FluxDerivation(Scene):
    def construct(self):
        self.camera.background_color='#101827'
        divergence_box(self)
        boundary_pillbox(self)
        boundary_strip(self)
