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
        coords=['x_0','y_0','z_0']
        coords[axis]+=r'\pm\Delta '+name+'/2'
        samples=MathTex(r'D_'+name+r'^\pm=D_'+name+'('+','.join(coords)+')',font_size=26)
        eq=VGroup(samples,MathTex(flux,font_size=27),MathTex(ratio,font_size=29)).arrange(DOWN,buff=.38).move_to([2.45,.8,0])
        if eq.width>7.0: eq.scale_to_fit_width(7.0)
        scene.play(FadeOut(current_eq),FadeIn(faces),GrowArrow(arrows[0]),GrowArrow(arrows[1]),FadeIn(terms))
        scene.play(Write(eq[0]));scene.wait(2);scene.play(Write(eq[1]));scene.wait(2)
        scene.play(Write(eq[2]));scene.wait(3)
        scene.play(FadeOut(faces),FadeOut(arrows),FadeOut(terms));current_eq=eq
    e0=MathTex(r'\nabla\!\cdot\mathbf D=\lim_{\Delta V\to0}\frac{\Phi_x+\Phi_y+\Phi_z}{\Delta V}\quad(1.1.30)',font_size=27).move_to([2.35,1.45,0])
    e3=MathTex(r'\nabla\!\cdot\mathbf D=\frac{\partial D_x}{\partial x}+\frac{\partial D_y}{\partial y}+\frac{\partial D_z}{\partial z}\quad(1.1.29)',font_size=27).move_to([2.35,.25,0])
    e4=MathTex(r'\nabla\!\cdot\mathbf D=\lim_{\Delta V\to0}\frac{\iint_{\Delta S}\mathbf D\cdot d\mathbf S}{\Delta V}\quad(1.1.31)',font_size=27).move_to([2.35,-.65,0])
    scene.play(FadeOut(current_eq),Write(e0));scene.wait(3);scene.play(Write(e3));scene.wait(3);scene.play(Write(e4));scene.wait(5)
    scene.play(*[FadeOut(m) for m in [title,edges,labels,volume,e0,e3,e4,note]])


def boundary_pillbox(scene):
    title=cn('图 1.1-11：由扁盒极限得到法向边界条件',30,BLUE_B).to_edge(UP)
    z=ValueTracker(1.05)
    origin=LEFT*3.7+DOWN*.4
    width=RIGHT*1.2
    depth=np.array([.43,.26,0.])
    corners=[origin-width-depth,origin+width-depth,origin+width+depth,origin-width+depth]
    interface=Polygon(*[origin+1.47*(p-origin) for p in corners],
                      color=BLUE_B,fill_opacity=.13)
    def cap(sign, color):
        return Polygon(*[p+sign*z.get_value()*UP for p in corners],
                       color=color,fill_opacity=.28,stroke_width=2)
    top_cap=always_redraw(lambda:cap(1,YELLOW))
    bottom_cap=always_redraw(lambda:cap(-1,GREEN_B))
    sides=always_redraw(lambda:VGroup(*[
        Polygon(p-z.get_value()*UP,q-z.get_value()*UP,q+z.get_value()*UP,p+z.get_value()*UP,
                color=GREY_B,fill_opacity=.09,stroke_width=1.2)
        for p,q in zip(corners,corners[1:]+corners[:1])]))
    normals=always_redraw(lambda:VGroup(*[
        Arrow(origin+sign*z.get_value()*UP,origin+sign*(z.get_value()+.64)*UP,
              buff=0,color=color)
        for sign,color in [(1,YELLOW),(-1,GREEN_B)]]))
    charges=VGroup(*[MathTex('+',font_size=22,color=RED_B).move_to(origin+x*RIGHT)
                     for x in [-.85,-.43,0,.43,.85]])
    labels=VGroup(cn('区域 1',21).move_to([-5.65,1.45,0]),
                  cn('区域 2',21).move_to([-5.65,-2.1,0]),
                  MathTex(r'+\hat{\mathbf s}',font_size=23,color=YELLOW).move_to([-2.65,1.75,0]),
                  MathTex(r'-\hat{\mathbf s}',font_size=23,color=GREEN_B).move_to([-2.65,-2.18,0]))
    area=MathTex(r'\Delta S_{\rm side}=P\Delta z\longrightarrow0,\quad\Delta S_{\rm cap}=\Delta S',
                 font_size=26).move_to([0,2.43,0])
    e1=MathTex(r'\iint_S\mathbf D\cdot d\mathbf S=\iiint_V\rho\,dV',font_size=30).move_to([2.5,1.4,0])
    e2=MathTex(r'(D_{1z}-D_{2z})\Delta S=\rho_s\Delta S',font_size=28).move_to([2.5,.55,0])
    e3=MathTex(r'D_{1z}-D_{2z}=\rho_s\quad(1.1.34)',font_size=30).move_to([2.5,-.3,0])
    e4=MathTex(r'\hat{\mathbf s}\cdot(\mathbf D_1-\mathbf D_2)=\rho_s\quad(1.1.35)',font_size=28).move_to([2.5,-1.15,0])
    note=cn('P 为底面周长。侧面随厚度消失，上下盖面积保持不变。',21).to_edge(DOWN,buff=.18)
    scene.play(FadeIn(title),Create(interface),FadeIn(bottom_cap),FadeIn(sides),
               FadeIn(top_cap),FadeIn(normals),FadeIn(charges),FadeIn(labels),FadeIn(note),Write(e1))
    scene.play(Write(area))
    scene.play(z.animate.set_value(.075),run_time=5)
    scene.play(Write(e2));scene.wait(3);scene.play(Write(e3));scene.wait(3);scene.play(Write(e4));scene.wait(5)
    scene.play(*[FadeOut(m) for m in list(scene.mobjects)])


def boundary_strip(scene):
    """图 1.1-17：沿跨界面带状面取极限，联动切向场及面电流。"""
    title=cn('图 1.1-17：带状积分与切向边界条件',30,BLUE_B).to_edge(UP)
    cx,cy=-3.2,-.3
    height=ValueTracker(1.4)
    interface=Line([cx-2,cy,0],[cx+2,cy,0],color=GREY_B,stroke_width=4)
    loop=always_redraw(lambda:Rectangle(width=2.9,height=height.get_value(),
                                        color=YELLOW,fill_color=BLUE_B,
                                        fill_opacity=.22).move_to([cx,cy,0]))
    top=always_redraw(lambda:Arrow([cx-.9,cy+height.get_value()/2,0],[cx+.9,cy+height.get_value()/2,0],buff=0,color=YELLOW,stroke_width=3))
    bottom=always_redraw(lambda:Arrow([cx+.9,cy-height.get_value()/2,0],[cx-.9,cy-height.get_value()/2,0],buff=0,color=YELLOW,stroke_width=3))
    normal=Arrow([cx-1.75,cy-.65,0],[cx-1.75,cy+.65,0],buff=0,color=GREEN_B)
    labels=VGroup(cn('区域 1',20).move_to([-5.55,1.35,0]),cn('区域 2',20).move_to([-5.55,-1.8,0]),MathTex(r'\hat{\mathbf n}',font_size=24,color=GREEN_B).next_to(normal,LEFT))
    short_edges=always_redraw(lambda:VGroup(*[
        Arrow([cx+side*1.45,cy+side*height.get_value()/2,0],
              [cx+side*1.45,cy-side*height.get_value()/2,0],
              buff=0,color=YELLOW,stroke_width=3,max_tip_length_to_length_ratio=.26)
        for side in (-1,1)]))
    dl_plus=MathTex(r'd\mathbf l=+\hat{\mathbf t}\,dl',font_size=22,color=YELLOW)
    dl_minus=MathTex(r'd\mathbf l=-\hat{\mathbf t}\,dl',font_size=22,color=YELLOW)
    dl_plus.add_updater(lambda m:m.move_to([cx,cy+height.get_value()/2+.25,0]))
    dl_minus.add_updater(lambda m:m.move_to([cx,cy-height.get_value()/2-.27,0]))
    delta=MathTex(r'\delta',font_size=24,color=YELLOW).move_to([-1.45,cy+.18,0])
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
    geometry=MathTex(r'\Delta S=\delta\Delta l,\qquad\hat{\mathbf s}=\hat{\mathbf t}\times\hat{\mathbf n}',
                     font_size=26).move_to([0,2.43,0])
    small_terms=MathTex(r'\iint_S\partial_t\mathbf D\cdot d\mathbf S=O(\delta\Delta l)',
                        font_size=25).move_to([2.65,.48,0])
    short_terms=MathTex(r'\int_{\text{short edges}}\mathbf H\cdot d\mathbf l=O(\delta)',
                        font_size=25).move_to([2.65,-.43,0])
    sheet_term=MathTex(r'\iint_S\mathbf J\cdot d\mathbf S\ \longrightarrow\ J_{sy}\Delta l',
                      font_size=25,color=RED_B).move_to([2.65,-1.34,0])
    faraday=MathTex(r'\oint_C\mathbf E\cdot d\mathbf l=-\partial_t\iint_S\mathbf B\cdot d\mathbf S',
                    font_size=25).move_to(eq1)
    thin_flux=MathTex(r'\left|\partial_t\iint_S\mathbf B\cdot d\mathbf S\right|=O(\delta\Delta l)\to0',
                      font_size=25).move_to(eq2)
    scene.play(FadeIn(title),Create(interface),FadeIn(loop),FadeIn(top),FadeIn(bottom),
               FadeIn(short_edges),GrowArrow(normal),FadeIn(labels),FadeIn(note),Write(eq1))
    scene.play(FadeIn(dl_plus),FadeIn(dl_minus),FadeIn(delta),Write(geometry))
    scene.play(GrowArrow(h1),GrowArrow(h2),FadeIn(hlabs),FadeIn(current),FadeIn(current_label))
    scene.play(Write(small_terms),Write(short_terms),Write(sheet_term),run_time=3)
    scene.wait(3)
    scene.play(height.animate.set_value(.10),FadeOut(small_terms),
               FadeOut(short_terms),run_time=5,rate_func=linear)
    scene.play(TransformMatchingTex(sheet_term,eq2));scene.wait(3)
    scene.play(Write(eq3));scene.wait(4)
    scene.play(FadeOut(h1),FadeOut(h2),FadeOut(hlabs),FadeOut(current),FadeOut(current_label),
               FadeOut(eq3),FadeIn(e1field),FadeIn(e2field),FadeIn(elabs),
               TransformMatchingTex(eq1,faraday),TransformMatchingTex(eq2,thin_flux))
    scene.play(Write(eq4));scene.wait(5)
    dl_plus.clear_updaters(); dl_minus.clear_updaters()
    scene.play(*[FadeOut(m) for m in list(scene.mobjects)])


class FluxDerivation(Scene):
    def construct(self):
        self.camera.background_color='#101827'
        divergence_box(self)
        boundary_pillbox(self)
        boundary_strip(self)
