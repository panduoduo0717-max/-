from manim import *
import numpy as np


def stokes_figures(scene):
    """图 1.1-13、14：环流微元及公共边抵消。"""
    def text(s, size=23, color=WHITE):
        return Text(s, font='Microsoft YaHei', font_size=size, color=color)
    def clear():
        scene.play(*[FadeOut(m) for m in list(scene.mobjects)])
    title=text('图 1.1-13：旋度的 z 分量与环流',30,BLUE_B).to_edge(UP)
    center=LEFT*3.0+DOWN*.25
    w,h=3.4,2.2
    surface=Rectangle(width=w,height=h,color=BLUE_B,fill_opacity=.10).move_to(center)
    p=[center+[-w/2,-h/2,0],center+[w/2,-h/2,0],center+[w/2,h/2,0],center+[-w/2,h/2,0]]
    edges=VGroup(*[Arrow(p[i],p[(i+1)%4],buff=0,color=YELLOW,stroke_width=5,max_tip_length_to_length_ratio=.12) for i in range(4)])
    edge_labels=VGroup(*[
        MathTex(s,font_size=21,color=YELLOW).next_to(edges[i].get_center(), side, buff=.1)
        for i,(s,side) in enumerate([
            (r'+\hat{\mathbf x}\,dx',UP),(r'+\hat{\mathbf y}\,dy',LEFT),
            (r'-\hat{\mathbf x}\,dx',DOWN),(r'-\hat{\mathbf y}\,dy',RIGHT)
        ])])
    xlab=MathTex(r'\Delta x',font_size=27).next_to(surface,DOWN,buff=.1)
    ylab=MathTex(r'\Delta y',font_size=27).next_to(surface,LEFT,buff=.12)
    normal=VGroup(Circle(radius=.13,color=GREEN),Dot(radius=.035,color=GREEN)).move_to(center)
    nlabel=MathTex(r'+\hat{\mathbf z}',font_size=24,color=GREEN).next_to(normal,UP,buff=.06)
    note=text('环流方向与面法向满足右手定则',21).move_to([2.45,1.45,0])
    steps=[r'\oint_C\mathbf H\cdot d\mathbf l',
           r'\Delta y[H_y(x_+)-H_y(x_-)]-\Delta x[H_x(y_+)-H_x(y_-)]',
           r'\frac{1}{\Delta x\Delta y}\oint_C\mathbf H\cdot d\mathbf l',
           r'(\nabla\times\mathbf H)_z=\frac{\partial H_y}{\partial x}-\frac{\partial H_x}{\partial y}']
    lines=[MathTex(s,font_size=27).move_to([2.35,.7-i*.68,0]) for i,s in enumerate(steps)]
    for line in lines:
        if line.width>5.7: line.scale_to_fit_width(5.7)
    defs=text('x± = x₀ ± Δx/2；y± = y₀ ± Δy/2',19).move_to([2.35,-2.3,0])
    scene.play(FadeIn(title),Create(surface),FadeIn(xlab),FadeIn(ylab),FadeIn(normal),FadeIn(nlabel),FadeIn(note))
    scene.play(LaggedStart(*[AnimationGroup(GrowArrow(a),FadeIn(l)) for a,l in zip(edges,edge_labels)],
                          lag_ratio=.4),Write(lines[0]),run_time=4)
    scene.play(Write(lines[1]),FadeIn(defs),Indicate(edges[1]),Indicate(edges[3]),run_time=3)
    scene.play(Indicate(edges[0]),Indicate(edges[2]),run_time=2)
    scene.play(Write(lines[2]),surface.animate.set_fill(BLUE,opacity=.25),run_time=2)
    scene.play(Write(lines[3]),run_time=2); scene.wait(5); clear()

    title=text('图 1.1-14：相邻面元的公共边抵消',30,BLUE_B).to_edge(UP)
    tiles=VGroup(*[Square(side_length=1.15,color=BLUE_B,fill_opacity=.08).move_to([x,y,0]) for x in [-3.725,-2.575,-1.425,-.275] for y in [-.575,.575]])
    a=Arrow([-2.63,-.40,0],[-2.63,.40,0],buff=0,color=YELLOW,stroke_width=5)
    b=Arrow([-2.52,.40,0],[-2.52,-.40,0],buff=0,color=GREEN,stroke_width=5)
    # 边界按面元分段，弯曲时与网格外缘共享相同节点。
    xs=np.linspace(-4.3,.3,5); ys=np.linspace(-1.15,1.15,3)
    boundary=VGroup(*[Line([xs[i],y,0],[xs[i+1],y,0],color=YELLOW,stroke_width=5) for y in ys[[0,-1]] for i in range(4)],
                    *[Line([x,ys[i],0],[x,ys[i+1],0],color=YELLOW,stroke_width=5) for x in xs[[0,-1]] for i in range(2)])
    explanation=text('公共边方向相反，环流相消',22).move_to([3,1.0,0])
    eq1=MathTex(r'\sum_i\oint_{C_i}\mathbf H\cdot d\mathbf l=\oint_C\mathbf H\cdot d\mathbf l',font_size=29).move_to([3,.25,0])
    eq2=MathTex(r'\iint_S(\nabla\times\mathbf H)\cdot d\mathbf S=\oint_C\mathbf H\cdot d\mathbf l\quad(1.1.56)',font_size=27).move_to([0,-2.35,0])
    for line in [eq1,eq2]:
        if line.width>6.0 and line is eq1: line.scale_to_fit_width(6.0)
        if line.width>12.0: line.scale_to_fit_width(12.0)
    scene.play(FadeIn(title),Create(tiles),FadeIn(explanation))
    scene.play(GrowArrow(a),GrowArrow(b),run_time=2); scene.wait(2)
    scene.play(FadeOut(a),FadeOut(b),Create(boundary),Write(eq1),run_time=3)
    # 先在三维空间构造 z=h(x,y)，再作斜投影；共边上的点采用同一映射。
    def bend(point):
        x,y,z=point
        u=x+2.0
        height=.32*(u/2.3)**2+.24*y*y
        return np.array([-2.0+.91*u+.22*y, -.1+.48*y+.72*height-.16*u, 0])
    curved_note=text('三维曲面的投影：共边仍相消',21).move_to(explanation)
    scene.play(tiles.animate.apply_function(bend),boundary.animate.apply_function(bend),
               Transform(explanation,curved_note),run_time=3)
    # 在曲面中央，参数曲面的正法向为 +z；边界按右手规则逆时针定向。
    normal_origin=bend(np.array([-2.,0.,0.]))
    normal_arrow=Arrow(normal_origin,normal_origin+UP*.65,buff=0,color=GREEN,stroke_width=4)
    normal_label=MathTex(r'd\mathbf S',font_size=24,color=GREEN).next_to(normal_arrow,UP,buff=.05)
    boundary_arrow=Arrow(bend(np.array([-3.4,-1.15,0.])),bend(np.array([-2.9,-1.15,0.])),buff=0,color=YELLOW,stroke_width=5)
    direction=text('面法向与边界方向遵循右手定则',20).move_to([3,-.55,0])
    scene.play(GrowArrow(normal_arrow),FadeIn(normal_label),GrowArrow(boundary_arrow),FadeIn(direction),Write(eq2))
    scene.wait(5); clear()


class StokesFigures(Scene):
    def construct(self):
        self.camera.background_color='#101827'
        stokes_figures(self)
