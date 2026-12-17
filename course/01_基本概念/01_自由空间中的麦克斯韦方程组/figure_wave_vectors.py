from manim import *
import numpy as np


def cn(s, size=24, color=WHITE):
    return Text(s, font="Microsoft YaHei", font_size=size, color=color)


def phase_snapshots(scene):
    title=cn('图 1.1-6：不同时刻的电场空间分布',30,BLUE_B).to_edge(UP)
    bases=[np.array([x,-2.25,0]) for x in (-4.2,0,4.2)]
    axes=VGroup(); curves=VGroup(); markers=VGroup(); labels=VGroup()
    for i,(base,offset) in enumerate(zip(bases,(0,PI/2,PI))):
        axes.add(Arrow(base,base+UP*4.3,buff=0,color=GREY_B,stroke_width=2),Arrow(base+LEFT*1.1,base+RIGHT*1.1,buff=0,color=GREY_B,stroke_width=2),MathTex('kz',font_size=22).next_to(base+UP*4.3,UP,buff=.05))
        # Each panel is a fixed snapshot; its marker selects the same phase kz-ωt = 0.
        curves.add(ParametricFunction(lambda u, b=base, p=offset:b+RIGHT*.85*np.cos(u-p)+UP*(u/(4*PI))*4,t_range=[0,4*PI],color=BLUE_B,stroke_width=3))
        target=base+RIGHT*.85+UP*(offset/(4*PI))*4
        markers.add(Dot(target,color=YELLOW,radius=.08))
        labels.add(MathTex(r'\omega t='+('0' if i==0 else (r'\pi/2' if i==1 else r'\pi')),font_size=25).move_to(base+DOWN*.45))
    formula=MathTex(r'E_x(z,t)=E_0\cos(kz-\omega t)',font_size=31).next_to(title,DOWN,buff=.23)
    caption=cn('黄色点为同一相位：时间增加时沿 +z 方向移动',23).to_edge(DOWN,buff=.2)
    scene.play(FadeIn(title),Write(formula),FadeIn(caption))
    for i in range(3):
        scene.play(Create(axes[i*3]),Create(axes[i*3+1]),FadeIn(axes[i*3+2]),Create(curves[i]),FadeIn(labels[i]),FadeIn(markers[i]),run_time=2)
    guide=VGroup(*[Arrow(markers[i].get_center()+RIGHT*.18,markers[i+1].get_center()+LEFT*.18,buff=0,color=YELLOW,stroke_width=3) for i in range(2)])
    scene.play(LaggedStart(*[GrowArrow(a) for a in guide],lag_ratio=.5));scene.wait(4)
    scene.play(*[FadeOut(x) for x in [caption,axes,curves,labels,markers,guide]])

    phase=ValueTracker(0)
    ax=Axes(x_range=[0,4*PI,PI],y_range=[-1.25,1.25,1],
            x_length=7.8,y_length=3.1,tips=False,
            axis_config={'color':GREY_B}).move_to([-2.3,-.45,0])
    xlabel=MathTex(r'kz',font_size=25).next_to(ax.x_axis,RIGHT,buff=.1)
    ylabel=MathTex(r'E_x/E_0',font_size=25).next_to(ax.y_axis,UP,buff=.1)
    wave=always_redraw(lambda:ax.plot(lambda u:np.cos(u-phase.get_value()),
                                      x_range=[0,4*PI],color=BLUE_B))
    peak=always_redraw(lambda:VGroup(
        Arrow(ax.c2p(phase.get_value(),0),ax.c2p(phase.get_value(),1),
              buff=0,color=YELLOW),
        Dot(ax.c2p(phase.get_value(),1),color=YELLOW,radius=.065)))
    readout=MathTex(r'kz=\omega t',font_size=32,color=YELLOW).move_to([3.5,1.15,0])
    motion=MathTex(r'\Delta z=\frac{\omega}{k}\Delta t=v_p\Delta t',
                   font_size=31).move_to([3.5,.15,0])
    inverted=MathTex(r'\omega t=\pi:\ E_x=-E_0\cos kz',
                     font_size=27).move_to([3.5,-1.0,0])
    note=cn('追踪相位为零的波峰。黄箭头是该处沿 x 方向的电场。',22).to_edge(DOWN)
    scene.play(Create(ax),FadeIn(xlabel),FadeIn(ylabel),FadeIn(wave),FadeIn(peak),
               Write(readout),FadeIn(note))
    scene.play(phase.animate.set_value(PI),Write(motion),run_time=5,rate_func=linear)
    scene.play(Write(inverted));scene.wait(4)
    scene.play(FadeOut(inverted))
    scene.play(phase.animate.set_value(2*PI),run_time=5,rate_func=linear)
    scene.wait(3)
    scene.play(*[FadeOut(m) for m in list(scene.mobjects)])


def vector_add_subtract(scene):
    title=cn('图 1.1-7：矢量的加法与减法',30,BLUE_B).to_edge(UP)
    o=np.array([-3.4,-.8,0]); a=np.array([3.5,.5,0]); b=np.array([1.,2.3,0])
    va=Arrow(o,o+a,buff=0,color=BLUE_B);vb=Arrow(o,o+b,buff=0,color=YELLOW)
    la=MathTex(r'\mathbf A',color=BLUE_B,font_size=30).next_to(va,DOWN);lb=MathTex(r'\mathbf B',color=YELLOW,font_size=30).next_to(vb,LEFT)
    bmove=vb.copy(); dashed=DashedLine(o+b,o+a+b,color=GREY_B)
    total=Arrow(o,o+a+b,buff=0,color=GREEN_B)
    eq=MathTex(r'\mathbf A+\mathbf B',font_size=34,color=GREEN_B).move_to([3.2,1.0,0])
    note=cn('平移 B，使其起点与 A 的终点相接',23).to_edge(DOWN)
    scene.play(FadeIn(title),GrowArrow(va),GrowArrow(vb),FadeIn(la),FadeIn(lb),FadeIn(note));scene.play(bmove.animate.shift(a),Create(dashed));scene.play(GrowArrow(total),Write(eq));scene.wait(3)
    scene.play(FadeOut(bmove),FadeOut(dashed),FadeOut(total),FadeOut(eq),FadeOut(note))
    neg=Arrow(o,o-b,buff=0,color=YELLOW); translated=neg.copy(); diff=Arrow(o,o+a-b,buff=0,color=GREEN_B)
    eq2=MathTex(r'\mathbf A-\mathbf B=\mathbf A+(-\mathbf B)',font_size=31).move_to([3.2,.8,0])
    note2=cn('将 B 反向得到 −B，再与 A 相加',23).to_edge(DOWN)
    scene.play(GrowArrow(neg),FadeIn(note2));scene.play(translated.animate.shift(a));scene.play(GrowArrow(diff),Write(eq2));scene.wait(4)
    scene.play(*[FadeOut(m) for m in [title,va,vb,la,lb,neg,translated,diff,eq2,note2]])


def cross_projection(scene):
    title=cn('图 1.1-8：矢量叉积',30,BLUE_B).to_edge(UP)
    o=np.array([-5.1,-.3,0]);a=2.8*RIGHT
    angle=ValueTracker(PI/5)
    def b():
        return 1.75*np.array([np.cos(angle.get_value()),np.sin(angle.get_value()),0])
    area=always_redraw(lambda:Polygon(o,o+a,o+a+b(),o+b(),
                                     fill_color=BLUE_B,fill_opacity=.2,color=BLUE_B))
    va=Arrow(o,o+a,buff=0,color=BLUE_B)
    vb=always_redraw(lambda:Arrow(o,o+b(),buff=0,color=YELLOW))
    projection=always_redraw(lambda:DashedLine(o+b(),o+b()[0]*RIGHT,color=YELLOW)
                             if abs(b()[1])>.025 else VGroup())
    la=MathTex(r'\mathbf A',color=BLUE_B,font_size=26).next_to(va,DOWN)
    lb=MathTex(r'\mathbf B',color=YELLOW,font_size=26)
    lb.add_updater(lambda m:m.next_to(o+b(),LEFT,buff=.12))
    normal_location=np.array([3.45,-1.28,0])
    def right_hand_symbol():
        height=b()[1]
        if abs(height)<.035:
            return VGroup()
        mark=Dot(radius=.06,color=GREEN_B) if height>0 else Cross(stroke_color=GREEN_B).scale(.10)
        return VGroup(Circle(radius=.23,color=GREEN_B),mark).move_to(normal_location)
    normal=always_redraw(right_hand_symbol)
    eq=MathTex(r'|\mathbf A\times\mathbf B|=AB\sin\theta',font_size=33).move_to([3.25,1.55,0])
    notes=VGroup(cn('虚线：高 B sin θ；底边：A',22),
                 cn('θ：A 与 B 的夹角，取 0 到 π',22),
                 cn('右手：四指从 A 转向 B，拇指给出方向',21),
                 cn('⊙ 向外，⊗ 向里；平行时叉积为零',21,GREEN_B)
                 ).arrange(DOWN,aligned_edge=LEFT,buff=.22).move_to([3.45,.0,0])
    scene.play(FadeIn(title),FadeIn(area),GrowArrow(va),FadeIn(vb),FadeIn(la),
               FadeIn(lb),FadeIn(projection),Write(eq),FadeIn(notes),FadeIn(normal))
    scene.play(angle.animate.set_value(PI/2),run_time=3);scene.wait(2)
    scene.play(angle.animate.set_value(0),run_time=3);scene.wait(2)
    scene.play(angle.animate.set_value(-PI/3),run_time=3);scene.wait(4)
    lb.clear_updaters()
    scene.play(*[FadeOut(m) for m in list(scene.mobjects)])
    title=cn('图 1.1-9：直角坐标系中矢量的投影',30,BLUE_B).to_edge(UP)
    o=np.array([-2.,-1.5,0]); ex=np.array([-1.0,-.55,0]);ey=np.array([1.3,0,0]);ez=np.array([0,1.2,0])
    x,y,z=1.1,2.,1.8
    axes=VGroup(*[Arrow(o,o+v*s,buff=0,color=GREY_B) for v,s in [(ex,2),(ey,2.6),(ez,2.4)]])
    end=o+x*ex+y*ey+z*ez; foot=o+x*ex+y*ey
    vec=Arrow(o,end,buff=0,color=YELLOW); projection=DashedLine(foot,end,color=YELLOW)
    components=VGroup(Arrow(o,o+x*ex,buff=0,color=BLUE_B),Arrow(o+x*ex,foot,buff=0,color=GREEN_B),Arrow(foot,end,buff=0,color=RED_B))
    labels=VGroup(MathTex('x',font_size=24).next_to(o+2*ex,DOWN),MathTex('y',font_size=24).next_to(o+2.6*ey,RIGHT),MathTex('z',font_size=24).next_to(o+2.4*ez,UP),MathTex(r'\mathbf A',font_size=25,color=YELLOW).next_to(end,UP))
    eq=MathTex(r'\mathbf A=\hat{\mathbf x}A_x+\hat{\mathbf y}A_y+\hat{\mathbf z}A_z',font_size=30).move_to([3.3,0,0])
    note=cn('三个分量按首尾相接还原矢量 A',22).to_edge(DOWN)
    scene.play(FadeIn(title),Create(axes),FadeIn(labels),GrowArrow(vec));scene.play(Create(projection));scene.play(LaggedStart(*[GrowArrow(c) for c in components],lag_ratio=.5),Write(eq),FadeIn(note),run_time=4);scene.wait(5)
    scene.play(*[FadeOut(m) for m in [title,axes,labels,vec,projection,components,eq,note]])


class WaveVectorFigures(Scene):
    def construct(self):
        self.camera.background_color='#101827'
        phase_snapshots(self)
        vector_add_subtract(self)
        cross_projection(self)
