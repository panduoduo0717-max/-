from manim import *
import numpy as np


def cn(s, size=24, color=WHITE):
    return Text(s, font="Microsoft YaHei", font_size=size, color=color)


def phase_snapshots(scene):
    title=cn('图 1.1-6：不同时刻的电场空间分布',30,BLUE_B).to_edge(UP)
    bases=[np.array([x,-2.25,0]) for x in (-4.2,0,4.2)]
    phase=ValueTracker(0)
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
    scene.play(*[FadeOut(x) for x in [title,formula,caption,axes,curves,labels,markers,guide]])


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
    o=np.array([-3.7,-1.7,0]);a=np.array([3.1,.5,0]);b=np.array([.9,2.,0]);tip=o+a+b
    area=Polygon(o,o+a,tip,o+b,fill_color=BLUE_B,fill_opacity=.2,color=BLUE_B)
    va=Arrow(o,o+a,buff=0,color=BLUE_B);vb=Arrow(o,o+b,buff=0,color=YELLOW)
    # The circle and dot are the standard representation of a vector out of the screen.
    outward=VGroup(Circle(radius=.24,color=GREEN_B).move_to(o),Dot(o,color=GREEN_B,radius=.07))
    eq=MathTex(r'|\mathbf A\times\mathbf B|=AB\sin\theta',font_size=33).move_to([3.1,.8,0])
    notes=VGroup(cn('大小：平行四边形的面积',23),cn('方向：垂直 A、B 所在平面',23),cn('圆点表示指向屏幕外',23,GREEN_B)).arrange(DOWN,aligned_edge=LEFT,buff=.27).move_to([3.1,-.65,0])
    la=MathTex(r'\mathbf A',color=BLUE_B,font_size=26).next_to(va,DOWN);lb=MathTex(r'\mathbf B',color=YELLOW,font_size=26).next_to(vb,LEFT)
    scene.play(FadeIn(title),GrowArrow(va),GrowArrow(vb),FadeIn(la),FadeIn(lb));scene.play(FadeIn(area),Write(eq));scene.play(FadeIn(outward),FadeIn(notes));scene.wait(5)
    scene.play(*[FadeOut(m) for m in [title,area,va,vb,la,lb,outward,eq,notes]])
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
