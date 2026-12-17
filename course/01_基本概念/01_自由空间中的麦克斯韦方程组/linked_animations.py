from manim import *
import numpy as np

# 示意中的参数均为归一化量；每次重新绘制只更新图形，不重新编译公式。
def linked_faraday(scene):
    text = lambda s, **kw: Text(s, font='Microsoft YaHei', **kw)
    title = text('法拉第定律：磁通变化与感应电场', font_size=30, color=BLUE_B).to_edge(UP)
    forms = [MathTex(s, font_size=31).move_to([0, 2.25, 0]) for s in [
        r'F_{em}=\oint_C\mathbf E\cdot d\mathbf l=-\frac{d\Psi}{dt}\quad(1.1.58)',
        r'\Psi=B\pi r^2\quad\Rightarrow\quad F_{em}=-\pi r^2\frac{dB}{dt}',
        r'2\pi r E_\phi=-\pi r^2\frac{dB}{dt}\quad\Rightarrow\quad E_\phi=-\frac r2\frac{dB}{dt}'
    ]]
    center = np.array([-3.5, -.65, 0.]); radius = 1.25
    b = ValueTracker(1.0); slope = ValueTracker(0.0)
    ring = Circle(radius=radius, color=GREY_B).move_to(center)
    points = [(x, y) for x in [-.65, 0, .65] for y in [-.65, 0, .65] if x*x+y*y < 1]
    dots = always_redraw(lambda: VGroup(*[Dot(center + x*RIGHT + y*UP, radius=.045+.034*b.get_value(), color=BLUE_B) for x,y in points]))
    def field_arrows():
        if abs(slope.get_value()) < 1e-9:
            return VGroup()
        sign = -1 if slope.get_value() > 0 else 1
        return VGroup(*[Arrow(center+radius*np.array([np.cos(a),np.sin(a),0]), center+radius*np.array([np.cos(a+sign*.29),np.sin(a+sign*.29),0]), buff=0, color=YELLOW, stroke_width=4, max_tip_length_to_length_ratio=.5) for a in np.linspace(0,TAU,8,endpoint=False)])
    arrows = always_redraw(field_arrows)
    descriptions = VGroup(text('蓝点：均匀磁场垂直屏幕向外',font_size=23,color=BLUE_B), text('黄色：沿圆周的感应电场',font_size=23,color=YELLOW), text('取向外法向，正环向为逆时针',font_size=23), text('r：回路半径；Ψ：磁通；F：电动势',font_size=21)).arrange(DOWN,aligned_edge=LEFT,buff=.22).move_to([2.15,-.36,0])
    b_label = MathTex(r'B/B_*=',font_size=28).move_to([.35,-2.05,0]); bnum = DecimalNumber(1,num_decimal_places=2,font_size=28).next_to(b_label,RIGHT,buff=.12)
    bnum.add_updater(lambda m: m.set_value(b.get_value()).next_to(b_label,RIGHT,buff=.12))
    s_label = MathTex(r'\frac{d(B/B_*)}{dt}= ',font_size=28).move_to([2.9,-2.05,0]); snum = DecimalNumber(0,num_decimal_places=2,include_sign=True,font_size=28).next_to(s_label,RIGHT,buff=.12)
    snum.add_updater(lambda m: m.set_value(slope.get_value()).next_to(s_label,RIGHT,buff=.12))
    footer=text('磁通增大：顺时针；减小：逆时针；不变：环向电场为零',font_size=21).to_edge(DOWN)
    scene.play(FadeIn(title), Write(forms[0]), FadeIn(ring), FadeIn(dots), FadeIn(arrows), FadeIn(descriptions), FadeIn(b_label), FadeIn(bnum), FadeIn(s_label), FadeIn(snum), FadeIn(footer))
    scene.wait(2)
    scene.play(TransformMatchingTex(forms[0], forms[1]),run_time=2); scene.wait(2)
    scene.play(TransformMatchingTex(forms[1], forms[2]),run_time=2); scene.wait(2)
    slope.set_value(.2)
    scene.play(b.animate.set_value(1.8),run_time=4,rate_func=linear)
    slope.set_value(0); scene.wait(1)
    slope.set_value(-.2)
    scene.play(b.animate.set_value(1.0),run_time=4,rate_func=linear)
    slope.set_value(0); scene.wait(3)
    bnum.clear_updaters(); snum.clear_updaters(); scene.play(*[FadeOut(m) for m in list(scene.mobjects)])


def linked_gauss(scene):
    text = lambda s, **kw: Text(s, font='Microsoft YaHei', **kw)
    title=text('点电荷：球面面积与电场强度联动',font_size=30,color=BLUE_B).to_edge(UP)
    forms=[MathTex(s,font_size=33).move_to([0,2.25,0]) for s in [
        r'\iiint_V\rho\,dV=\iint_S d\mathbf S\cdot\mathbf D\quad(1.1.69)',
        r'4\pi r^2\epsilon_0E=q',
        r'\mathbf E=\hat{\mathbf r}\frac{q}{4\pi\epsilon_0r^2}\quad(1.1.70)']]
    center=np.array([-3.5,-.55,0]); radius=ValueTracker(.75)
    circ=always_redraw(lambda: DashedVMobject(Circle(radius=radius.get_value(),color=GREY_B).move_to(center)))
    charge=VGroup(Dot(center,radius=.16,color=RED),text('+',font_size=25).move_to(center))
    def vectors():
        r=radius.get_value(); length=.58*(.75/r)**2
        return VGroup(*[Arrow(center+r*np.array([np.cos(a),np.sin(a),0]),center+(r+length)*np.array([np.cos(a),np.sin(a),0]),buff=0,color=BLUE_B,stroke_width=3,max_tip_length_to_length_ratio=.4) for a in np.linspace(0,TAU,12,endpoint=False)])
    field=always_redraw(vectors)
    notes=VGroup(text('q 固定；自由空间中电场具有球对称性',font_size=22),text('虚线圆为高斯球面的截面',font_size=22),text('蓝色箭头在球面上，长度表示场强',font_size=22,color=BLUE_B),text('r 增大一倍：面积变为 4 倍，E 变为 1/4',font_size=22)).arrange(DOWN,aligned_edge=LEFT,buff=.25).move_to([2.0,-.3,0])
    rl=MathTex(r'r/r_0=',font_size=27).move_to([.25,-2.05,0]); rn=DecimalNumber(1,num_decimal_places=2,font_size=27).next_to(rl,RIGHT,buff=.1)
    en=DecimalNumber(1,num_decimal_places=2,font_size=27); el=MathTex(r'E/E_0=',font_size=27).move_to([3.2,-2.05,0]); en.next_to(el,RIGHT,buff=.1)
    rn.add_updater(lambda m:m.set_value(radius.get_value()/.75).next_to(rl,RIGHT,buff=.1)); en.add_updater(lambda m:m.set_value((.75/radius.get_value())**2).next_to(el,RIGHT,buff=.1))
    foot=text('r：球半径；ε₀：自由空间介电常数；净电通量始终为 q',font_size=21).to_edge(DOWN)
    scene.play(FadeIn(title),Write(forms[0]),FadeIn(charge),FadeIn(circ),FadeIn(field),FadeIn(notes),FadeIn(rl),FadeIn(rn),FadeIn(el),FadeIn(en),FadeIn(foot)); scene.wait(2)
    scene.play(TransformMatchingTex(forms[0],forms[1]),run_time=2); scene.wait(2)
    scene.play(TransformMatchingTex(forms[1],forms[2]),run_time=2); scene.wait(2)
    scene.play(radius.animate.set_value(1.5),run_time=6,rate_func=linear); scene.wait(3)
    rn.clear_updaters(); en.clear_updaters(); scene.play(*[FadeOut(m) for m in list(scene.mobjects)])


def linked_wave(scene):
    text=lambda s, **kw:Text(s,font='Microsoft YaHei',**kw)
    title=text('平面波：公式、波形与固定点电场',font_size=30,color=BLUE_B).to_edge(UP)
    forms=[MathTex(s,font_size=31).move_to([0,2.25,0]) for s in [
        r'E_x=E_0\cos(kz-\omega t)\quad(1.1.18)',
        r'\partial_z^2E_x=-k^2E_x,\quad\partial_t^2E_x=-\omega^2E_x',
        r'(-k^2+\mu_0\epsilon_0\omega^2)E_x=0\quad\Rightarrow\quad k^2=\mu_0\epsilon_0\omega^2\quad(1.1.19)']]
    ax=Axes(x_range=[0,8,2],y_range=[-1.2,1.2,1],x_length=6.2,y_length=2.7,tips=False,axis_config={'color':GREY_B}).move_to([-2.7,-.35,0])
    phase=ValueTracker(0); z=2.0
    curve=always_redraw(lambda:ax.plot(lambda x:np.cos(x-phase.get_value()),x_range=[0,8],color=BLUE_B))
    point=always_redraw(lambda:Dot(ax.c2p(z,np.cos(z-phase.get_value())),color=YELLOW,radius=.08))
    # Draw a short arrow at zero to avoid degenerate Arrow geometry.
    def point_field():
        val=np.cos(z-phase.get_value()); start=ax.c2p(z,0); end=ax.c2p(z,val if abs(val)>.015 else .015)
        return Arrow(start,end,buff=0,color=YELLOW,stroke_width=4,max_tip_length_to_length_ratio=.3)
    vector=always_redraw(point_field)
    label=text('固定位置 z₀',font_size=20,color=YELLOW).next_to(ax.c2p(z,-1.2),DOWN,buff=.12)
    zlabel=MathTex(r'+z',font_size=25).next_to(ax,RIGHT,buff=.15)
    vlabel=MathTex(r'E_x/E_0=',font_size=27).move_to([4.0,.15,0]); value=DecimalNumber(0,num_decimal_places=2,include_sign=True,font_size=27).next_to(vlabel,RIGHT,buff=.1)
    value.add_updater(lambda m:m.set_value(np.cos(z-phase.get_value())).next_to(vlabel,RIGHT,buff=.1))
    note=VGroup(text('曲线：各位置的电场分量',font_size=21,color=BLUE_B),text('黄箭头：固定位置的瞬时电场',font_size=21,color=YELLOW),text('k：波数；ω：角频率',font_size=21),text('相位增大时波形沿 +z 传播',font_size=21)).arrange(DOWN,aligned_edge=LEFT,buff=.22).move_to([3.9,-1.1,0])
    foot=text('E₀：振幅；t：时间；μ₀、ε₀：自由空间参数',font_size=21).to_edge(DOWN)
    scene.play(FadeIn(title),Write(forms[0]),Create(ax),FadeIn(curve),FadeIn(point),FadeIn(vector),FadeIn(label),FadeIn(zlabel),FadeIn(vlabel),FadeIn(value),FadeIn(note),FadeIn(foot)); scene.wait(2)
    scene.play(TransformMatchingTex(forms[0],forms[1]),run_time=2); scene.wait(2)
    scene.play(TransformMatchingTex(forms[1],forms[2]),run_time=2); scene.wait(2)
    scene.play(phase.animate.set_value(2*PI),run_time=8,rate_func=linear); scene.wait(3)
    value.clear_updaters(); scene.play(*[FadeOut(m) for m in list(scene.mobjects)])

class LinkedPreview(Scene):
    def construct(self):
        self.camera.background_color='#101827'
        linked_faraday(self); linked_gauss(self); linked_wave(self)
