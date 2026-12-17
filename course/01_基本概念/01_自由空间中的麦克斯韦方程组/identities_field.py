from manim import *
import numpy as np


def identities_field(scene):
    """具体光滑场：以局部通量、环流说明两个矢量恒等式。"""
    def text(s, size=21, color=WHITE):
        return Text(s, font='Microsoft YaHei', font_size=size, color=color)
    title = text('旋度的散度与梯度的旋度：场图示例', 30, BLUE_B).to_edge(UP)
    left = np.array([-3.4, -.35, 0.])
    right = np.array([3.4, -.35, 0.])
    axes = VGroup(*[VGroup(Line(c+1.65*LEFT,c+1.65*RIGHT,color=GREY_D),Line(c+1.65*DOWN,c+1.65*UP,color=GREY_D)) for c in (left,right)])
    def arrows(center, field, color):
        out = VGroup()
        for x in (-1.1,-.55,0,.55,1.1):
            for y in (-1.1,-.55,0,.55,1.1):
                v = np.array([*field(x,y),0.])*.27
                if np.linalg.norm(v) > .03:
                    p = center+np.array([x,y,0.])
                    out.add(Arrow(p-v/2,p+v/2,buff=0,color=color,stroke_width=2.5,max_tip_length_to_length_ratio=.4))
        return out
    # A = z-hat (x²+y²)/2, curl A=(y,-x,0), div(curl A)=0.
    curl_field = arrows(left,lambda x,y:(y,-x),BLUE_B)
    # Φ=(x²+y²)/2, grad Φ=(x,y,0), curl(grad Φ)=0.
    grad_field = arrows(right,lambda x,y:(x,y),YELLOW)
    labels = VGroup(text('旋度场：各对面净通量抵消',21,BLUE_B).move_to([-3.4,1.6,0]),text('梯度场：闭合回路净环流为零',21,YELLOW).move_to([3.4,1.6,0]))
    examples = VGroup(MathTex(r'\mathbf A=\hat{\mathbf z}(x^2+y^2)/2',font_size=25),MathTex(r'\nabla\times\mathbf A=(y,-x,0)',font_size=25)).arrange(DOWN,buff=.17).move_to([-3.4,-2.6,0])
    examples2 = VGroup(MathTex(r'\Phi=(x^2+y^2)/2',font_size=25),MathTex(r'\nabla\Phi=(x,y,0)',font_size=25)).arrange(DOWN,buff=.17).move_to([3.4,-2.6,0])
    box1=Square(side_length=.8,color=WHITE).move_to(left+np.array([.4,.3,0]))
    box2=Square(side_length=.8,color=WHITE).move_to(right+np.array([.4,.3,0]))
    trace=TracedPath(lambda: tracer.get_center(),stroke_color=RED_B,stroke_width=4,dissipating_time=1.0)
    tracer=Dot(box2.get_corner(DL),radius=.055,color=RED_B)
    loop=VMobject().set_points_as_corners([box2.get_corner(DL),box2.get_corner(DR),box2.get_corner(UR),box2.get_corner(UL),box2.get_corner(DL)])
    eq=VGroup(MathTex(r'\nabla\!\cdot(\nabla\!\times\mathbf A)=0\quad(1.1.63)',font_size=27),MathTex(r'\nabla\!\times(\nabla\Phi)=0\quad(1.1.64)',font_size=27)).arrange(RIGHT,buff=.85).move_to([0,2.2,0])
    footer=text('A：矢量场；Φ：标量场；示例要求连续二阶偏导',20).to_edge(DOWN,buff=.1)
    scene.play(FadeIn(title),Write(eq),Create(axes),FadeIn(labels),FadeIn(footer))
    scene.play(LaggedStart(*[GrowArrow(a) for a in curl_field],lag_ratio=.015),LaggedStart(*[GrowArrow(a) for a in grad_field],lag_ratio=.015),FadeIn(examples),FadeIn(examples2),run_time=3)
    scene.play(Create(box1),Create(box2),FadeIn(tracer),Create(trace))
    scene.play(MoveAlongPath(tracer,loop),box1.animate.shift(UP*.3+LEFT*.25),run_time=5,rate_func=linear)
    scene.wait(4)
    scene.remove(trace)
    scene.play(*[FadeOut(m) for m in list(scene.mobjects)])


class IdentitiesFieldPreview(Scene):
    def construct(self):
        self.camera.background_color = '#101827'
        identities_field(self)
