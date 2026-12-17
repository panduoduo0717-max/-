from manim import *
import numpy as np


def coordinate_elements(scene, spherical=False):
    """关联图 1.1-18、19 中的坐标边长、面积元与体积元。"""
    def text(s, size=24):
        return Text(s, font='Microsoft YaHei', font_size=size)
    title=text('球坐标：由线元构造面积元和体积元' if spherical else '柱坐标：由线元构造面积元和体积元',30).to_edge(UP)
    o=np.array([-3.2,-1.15,0.])
    ex=np.array([1.55,.25,0.]); ey=np.array([.75,.9,0.]); ez=np.array([0.,1.35,0.])
    p=lambda i,j,k:o+i*ex+j*ey+k*ez
    edges=VGroup(*[Line(p(*a),p(*b),color=GREY_B,stroke_width=2) for a,b in [((0,0,0),(1,0,0)),((0,1,0),(1,1,0)),((0,0,1),(1,0,1)),((0,1,1),(1,1,1)),((0,0,0),(0,1,0)),((1,0,0),(1,1,0)),((0,0,1),(0,1,1)),((1,0,1),(1,1,1)),((0,0,0),(0,0,1)),((1,0,0),(1,0,1)),((0,1,0),(0,1,1)),((1,1,0),(1,1,1))]])
    l1,l2,l3=(r'dr',r'r\,d\theta',r'r\sin\theta\,d\phi') if spherical else (r'd\rho',r'\rho\,d\phi',r'dz')
    lengths=[l1,l2,l3]
    lab=VGroup(*[MathTex(s,font_size=28,color=c) for s,c in zip(lengths,[YELLOW,GREEN_B,BLUE_B])])
    lab[0].next_to(Line(p(0,0,0),p(1,0,0)),DOWN,buff=.08)
    lab[1].next_to(Line(p(1,0,0),p(1,1,0)),RIGHT,buff=.08)
    lab[2].next_to(Line(p(0,0,0),p(0,0,1)),LEFT,buff=.08)
    face=Polygon(p(0,0,0),p(1,0,0),p(1,1,0),p(0,1,0),stroke_color=YELLOW,fill_color=YELLOW,fill_opacity=.28)
    arc_note=text('图为足够小的曲线坐标微元；用局部正交边长计算。',20).to_edge(DOWN)
    intro=text('三条相互垂直的边长',24).move_to([2.65,1.0,0])
    line=MathTex(l1+','+l2+','+l3,font_size=32).move_to([2.65,.45,0])
    if spherical:
        area=MathTex(r'dS_{\phi}=dr\,(r\,d\theta)=r\,dr\,d\theta',font_size=31)
        volume=MathTex(r'dV=dr\,(r\,d\theta)(r\sin\theta\,d\phi)=r^2\sin\theta\,dr\,d\theta\,d\phi',font_size=30)
    else:
        area=MathTex(r'dS_z=d\rho\,(\rho\,d\phi)=\rho\,d\rho\,d\phi',font_size=31)
        volume=MathTex(r'dV=d\rho\,(\rho\,d\phi)\,dz=\rho\,d\rho\,d\phi\,dz',font_size=30)
    area.move_to([2.65,-.35,0]); volume.move_to([1.1,-2.35,0])
    if area.width>6.2: area.scale_to_fit_width(6.2).set_x(2.65)
    if volume.width>11.7: volume.scale_to_fit_width(11.7).set_x(0)
    scene.play(FadeIn(title),Create(edges),FadeIn(lab),FadeIn(arc_note),FadeIn(intro),Write(line))
    scene.play(FadeIn(face),Indicate(lab[0]),Indicate(lab[1]),Write(area),run_time=3)
    scene.play(Indicate(lab[2]),Write(volume),run_time=3)
    scene.wait(7)
    scene.play(*[FadeOut(m) for m in list(scene.mobjects)])


class CoordinateElements(Scene):
    def construct(self):
        self.camera.background_color='#101827'
        coordinate_elements(self)
        coordinate_elements(self, spherical=True)
