from manim import *
import numpy as np
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from linked_animations import linked_faraday, linked_gauss, linked_wave
from figure_frequency import frequency_figure, phase_figure
from figure_wave_vectors import phase_snapshots, vector_add_subtract, cross_projection
from figure_flux import divergence_box, boundary_pillbox, boundary_strip
from figure_stokes import stokes_figures
from figure_divergence_theorem import divergence_theorem
from coordinate_elements import coordinate_elements
from spectrum_scales import spectrum_scales
from point_charge_flux import point_charge_flux
from potential_gradient import potential_gradient
from radial_potential import radial_potential
from gauss_charge import gauss_charge
from identities_field import identities_field
from continuity_field import continuity_field
from maxwell_field_links import displacement_current, magnetic_flux_closure, transverse_fields

# 根据教材第 1.1 节正文编排；不包括课后习题。
class IntegratedLesson(Scene):
    lesson_part = 'all'

    def construct(self):
        def begin_part(name):
            self.next_section(name, skip_animations=self.lesson_part not in ('all', name))
        begin_part('introduction')
        self.camera.background_color = '#101827'
        def txt(s, size=24, color=WHITE): return Text(s, font='Microsoft YaHei', font_size=size, color=color)
        def slide(title, statements, formulas):
            h = txt(title, 31, BLUE_B).to_edge(UP)
            b = VGroup(*[txt(s) for s in statements]).arrange(DOWN, aligned_edge=LEFT, buff=.16).next_to(h, DOWN, buff=.3).to_edge(LEFT,buff=.55)
            if b.width > 12.5: b.scale_to_fit_width(12.5).to_edge(LEFT,buff=.55)
            f = VGroup(*[MathTex(s, font_size=31) for s in formulas]).arrange(DOWN, buff=.22).next_to(b, DOWN, buff=.35)
            if formulas:
                if f.width > 12.0: f.scale_to_fit_width(12.0)
                max_height = max(0.8, b.get_bottom()[1] - 0.3 + 3.45)
                if f.height > max_height: f.scale_to_fit_height(max_height)
                f.next_to(b, DOWN, buff=.3).set_x(0)
            self.play(FadeIn(h), FadeIn(b))
            if formulas: self.play(LaggedStart(*[Write(x) for x in f],lag_ratio=.3),run_time=3)
            self.wait(10)
            self.play(FadeOut(h), FadeOut(b), FadeOut(f))
        def cn(s, size=26, color=WHITE): return Text(s, font='Microsoft YaHei', font_size=size, color=color)
        def charge_animation():
            heading = cn('电荷产生电场：高斯定律', 32).to_edge(UP)
            eq = MathTex(r'\nabla\cdot\mathbf D=\rho\qquad(1.1.3)', font_size=37).next_to(heading, DOWN)
            charge = VGroup(Dot(radius=.18, color=RED), cn('+',27).move_to(ORIGIN)).shift(LEFT*2.8+DOWN*.5)
            field = VGroup(*[Arrow(charge.get_center()+.35*np.array([np.cos(a),np.sin(a),0]), charge.get_center()+1.55*np.array([np.cos(a),np.sin(a),0]), buff=0, color=BLUE_B, stroke_width=3) for a in np.linspace(0,TAU,12,endpoint=False)])
            gauss = DashedVMobject(Circle(radius=1.1, color=GREY_B).move_to(charge))
            notes = VGroup(cn('正电荷：电位移由内向外',24),cn('闭合面净通量由包围电荷决定',24),cn('箭头表示场的方向，不是物质流',22,GREY_B)).arrange(DOWN,aligned_edge=LEFT,buff=.3).shift(RIGHT*2.6+DOWN*.4)
            self.play(Write(heading), Write(eq), FadeIn(charge)); self.play(LaggedStart(*[GrowArrow(a) for a in field],lag_ratio=.08), Create(gauss), FadeIn(notes),run_time=3); self.wait(5)
            self.play(*[FadeOut(m) for m in [heading,eq,charge,field,gauss,notes]])
        def induction_animation():
            heading=cn('变化的磁场产生环形电场',32).to_edge(UP)
            eq=MathTex(r'\nabla\times\mathbf E=-\frac{\partial\mathbf B}{\partial t}\qquad(1.1.2)',font_size=37).next_to(heading,DOWN)
            center=LEFT*2.8+DOWN*.6
            clock=ValueTracker(0)
            dots=always_redraw(lambda:VGroup(*[
                Dot(center+x*RIGHT+y*UP,color=BLUE_B,radius=.05+.055*clock.get_value())
                for x in [-.55,0,.55] for y in [-.55,0,.55]]))
            ring=Circle(radius=1.4,color=YELLOW).move_to(center)
            # Clockwise circulation: increasing B out of the screen induces inward B.
            arrows=VGroup(*[Arrow(center+1.4*np.array([np.cos(a),np.sin(a),0]),center+1.4*np.array([np.cos(a-.24),np.sin(a-.24),0]),buff=0,color=YELLOW,stroke_width=4,max_tip_length_to_length_ratio=.6) for a in np.linspace(0,TAU,8,endpoint=False)])
            notes=VGroup(cn('蓝点：磁场垂直屏幕向外',24,BLUE_B),cn('点变大时，磁通量随时间增加',24),cn('黄色箭头：感应电场顺时针环绕',24,YELLOW),cn('磁场保持恒定时，感应环流降为零',23)).arrange(DOWN,aligned_edge=LEFT,buff=.3).shift(RIGHT*2.5+DOWN*.4)
            self.play(Write(heading),Write(eq),FadeIn(dots),FadeIn(notes),Create(ring)); self.wait(2)
            self.add(arrows)
            self.play(clock.animate.set_value(1),run_time=5,rate_func=linear)
            self.remove(arrows)
            self.wait(4)
            self.play(*[FadeOut(m) for m in [heading,eq,dots,ring,notes]])
        def wave_animation():
            heading=cn('无源自由空间中的平面电磁波',32).to_edge(UP)
            eq=MathTex(r'\nabla^2\mathbf E-\mu_0\epsilon_0\frac{\partial^2\mathbf E}{\partial t^2}=0\qquad(1.1.16)',font_size=35).next_to(heading,DOWN)
            axes=Axes(x_range=[0,10,2],y_range=[-1.5,1.5,1],x_length=10,y_length=3, tips=False,axis_config={'color':GREY_B}).shift(DOWN*.6)
            time=ValueTracker(0)
            wave=always_redraw(lambda: axes.plot(lambda x: np.sin(1.4*x-time.get_value()),x_range=[0,10],color=BLUE_B))
            direction=Arrow(axes.c2p(2,-1.5),axes.c2p(5,-1.5),buff=0,color=WHITE)
            label=cn('传播方向',22).next_to(direction,DOWN,buff=.1)
            note=cn('示意电场横向分量随位置和时间的变化；波沿 +z 传播',23).to_edge(DOWN)
            self.play(Write(heading),Write(eq),Create(axes),Create(wave),GrowArrow(direction),FadeIn(label),FadeIn(note)); self.play(time.animate.set_value(8),run_time=8,rate_func=linear); self.wait(2)
        title = txt('1.1 自由空间中的麦克斯韦方程组', 31, BLUE_B).to_edge(UP)
        entries = [
            (r'\nabla\times\mathbf H(\mathbf r,t)=\frac{\partial\mathbf D(\mathbf r,t)}{\partial t}+\mathbf J(\mathbf r,t)\quad(1.1.1)', '安培定律（含位移电流）'),
            (r'\nabla\times\mathbf E(\mathbf r,t)=-\frac{\partial\mathbf B(\mathbf r,t)}{\partial t}\quad(1.1.2)', '法拉第电磁感应定律'),
            (r'\nabla\cdot\mathbf D(\mathbf r,t)=\rho(\mathbf r,t)\quad(1.1.3)', '电场的高斯定律'),
            (r'\nabla\cdot\mathbf B(\mathbf r,t)=0\quad(1.1.4)', '磁场的高斯定律'),
        ]
        rows = VGroup(*[VGroup(MathTex(formula, font_size=29), txt(name, 23, BLUE_B)).arrange(RIGHT, buff=.4) for formula, name in entries]).arrange(DOWN, aligned_edge=LEFT, buff=.38).next_to(title, DOWN, buff=.55)
        if rows.width > 12.0: rows.scale_to_fit_width(12.0)
        rows.set_x(0)
        self.play(FadeIn(title)); self.play(LaggedStart(*[FadeIn(row) for row in rows], lag_ratio=.3), run_time=4); self.wait(9)
        self.play(FadeOut(title), FadeOut(rows))
        slide('场量、源及其单位', ['E：电场强度（V/m）；B：磁通量密度（Wb/m²）。', 'H：磁场强度（A/m）；D：电位移（C/m²）。', 'J：电流密度（A/m²）；ρ：电荷密度（C/m³）。', 'r：空间位置；t：时间；∂/∂t：固定位置的时间变化率。', '矢量写为粗体。∇ 对空间坐标求导，∇× 取旋度，∇· 取散度。'], [])
        slide('安培定律：电流和位移电流', ['H 是磁场强度；J 是传导电流密度；D 是电位移。', '电流以及随时间变化的电位移共同决定 H 的旋度。', '∇×H 描述磁场在一点附近的环流趋势。'], [r'\nabla\times\mathbf H=\mathbf J+\frac{\partial\mathbf D}{\partial t}\qquad(1.1.1)'])
        slide('法拉第定律与两个高斯定律', ['B 的时间变化产生环形电场；负号体现楞次定律。', 'ρ 是体电荷密度；它决定 D 的散度。', 'B 的散度为零：穿过任意闭合面的磁通净值为零。'], [r'\nabla\times\mathbf E=-\frac{\partial\mathbf B}{\partial t}\quad(1.1.2)',r'\nabla\cdot\mathbf D=\rho\quad(1.1.3),\qquad\nabla\cdot\mathbf B=0\quad(1.1.4)'])
        charge_animation()
        induction_animation()
        magnetic_flux_closure(self)
        heading=txt('电流周围的磁场：安培定律',31,BLUE_B).to_edge(UP)
        center=LEFT*2.5+DOWN*.4
        conductor=Circle(radius=.23,color=RED).move_to(center); current=Dot(center,color=RED,radius=.075)
        rings=VGroup(*[Circle(radius=r,color=BLUE_B,stroke_width=2).move_to(center) for r in [.65,1.05,1.45]])
        arrows=VGroup(*[Arrow(center+np.array([r,0,0]),center+np.array([r,.25,0]),buff=0,color=YELLOW,stroke_width=3) for r in [.65,1.05,1.45]])
        note=VGroup(txt('红点：电流垂直屏幕向外',23,RED_B),txt('磁场沿导线周围环绕',23,BLUE_B),txt('电流方向与环绕方向符合右手定则',23)).arrange(DOWN,aligned_edge=LEFT,buff=.3).shift(RIGHT*2.2)
        self.play(FadeIn(heading),Create(conductor),FadeIn(current),FadeIn(note)); self.play(LaggedStart(*[Create(r) for r in rings],lag_ratio=.3),LaggedStart(*[GrowArrow(a) for a in arrows],lag_ratio=.3),run_time=4); self.wait(5)
        self.play(*[FadeOut(m) for m in list(self.mobjects)])
        displacement_current(self)
        slide('连续性方程的推导', ['对安培定律两边取散度；旋度的散度恒为零。', '把电场高斯定律代入，得到电荷守恒的微分形式。'], [r'\nabla\cdot(\nabla\times\mathbf H)=\nabla\cdot\mathbf J+\frac{\partial}{\partial t}(\nabla\cdot\mathbf D)=0',r'\nabla\cdot\mathbf J=-\frac{\partial\rho}{\partial t}\qquad(1.1.5)'])
        continuity_field(self)
        slide('电荷连续性与自由空间本构关系', ['流出微元的电流使其中的电荷减少。', 'ε₀ 为自由空间介电常数，μ₀ 为自由空间磁导率。', '常数近似值：ε₀ ≈ 8.85×10⁻¹² F/m，μ₀ ≈ 4π×10⁻⁷ H/m。'], [r'\nabla\cdot\mathbf J=-\frac{\partial\rho}{\partial t}\qquad(1.1.5)',r'\mathbf D=\epsilon_0\mathbf E\quad(1.1.6a),\qquad\mathbf B=\mu_0\mathbf H\quad(1.1.6b)'])
        slide('无源区域的方程', ['无源仅指所研究的区域内 J = 0、ρ = 0；其他区域仍可能存在源。', '将自由空间本构关系代入，得到无源区域的方程。'], [r'\nabla\times\mathbf H=\epsilon_0\frac{\partial\mathbf E}{\partial t}\quad(1.1.7),\quad \nabla\times\mathbf E=-\mu_0\frac{\partial\mathbf H}{\partial t}\quad(1.1.8)',r'\nabla\cdot\mathbf E=0\quad(1.1.9),\qquad\nabla\cdot\mathbf H=0\quad(1.1.10)'])
        slide('无源方程的直角坐标分量（一）', ['将旋度按直角坐标的 x、y、z 分量展开。', '下标表示相应坐标方向上的分量。'], [r'\frac{\partial H_z}{\partial y}-\frac{\partial H_y}{\partial z}=\epsilon_0\frac{\partial E_x}{\partial t}\qquad(1.1.11a)',r'\frac{\partial H_x}{\partial z}-\frac{\partial H_z}{\partial x}=\epsilon_0\frac{\partial E_y}{\partial t}\qquad(1.1.11b)',r'\frac{\partial H_y}{\partial x}-\frac{\partial H_x}{\partial y}=\epsilon_0\frac{\partial E_z}{\partial t}\qquad(1.1.11c)'])
        slide('无源方程的直角坐标分量（二）', ['法拉第定律的三个分量。'], [r'\frac{\partial E_z}{\partial y}-\frac{\partial E_y}{\partial z}=-\mu_0\frac{\partial H_x}{\partial t}\qquad(1.1.12a)',r'\frac{\partial E_x}{\partial z}-\frac{\partial E_z}{\partial x}=-\mu_0\frac{\partial H_y}{\partial t}\qquad(1.1.12b)',r'\frac{\partial E_y}{\partial x}-\frac{\partial E_x}{\partial y}=-\mu_0\frac{\partial H_z}{\partial t}\qquad(1.1.12c)'])
        slide('无源方程的直角坐标分量（三）', ['电场与磁场的散度均为零。'], [r'\frac{\partial E_x}{\partial x}+\frac{\partial E_y}{\partial y}+\frac{\partial E_z}{\partial z}=0\qquad(1.1.13)',r'\frac{\partial H_x}{\partial x}+\frac{\partial H_y}{\partial y}+\frac{\partial H_z}{\partial z}=0\qquad(1.1.14)'])
        slide('展开直角坐标分量：以 x 分量为例', ['下标 x、y、z 表示矢量沿相应坐标轴的分量。', '对第一式取时间导数，再用后两式消去磁场分量。'], [r'\frac{\partial H_z}{\partial y}-\frac{\partial H_y}{\partial z}=\epsilon_0\frac{\partial E_x}{\partial t}\qquad(1.1.11a)',r'\frac{\partial E_x}{\partial z}-\frac{\partial E_z}{\partial x}=-\mu_0\frac{\partial H_y}{\partial t}\qquad(1.1.12b)',r'\frac{\partial E_y}{\partial x}-\frac{\partial E_x}{\partial y}=-\mu_0\frac{\partial H_z}{\partial t}\qquad(1.1.12c)'])
        slide('消去磁场，整理电场分量', ['补充展开：利用偏导数的交换，并对电场散度方程求 x 偏导。', '因此混合偏导数之和等于 −∂²Eₓ/∂x²。'], [r'\mu_0\epsilon_0\frac{\partial^2 E_x}{\partial t^2}=-\frac{\partial}{\partial y}\left(\frac{\partial E_y}{\partial x}-\frac{\partial E_x}{\partial y}\right)+\frac{\partial}{\partial z}\left(\frac{\partial E_x}{\partial z}-\frac{\partial E_z}{\partial x}\right)',r'\frac{\partial E_x}{\partial x}+\frac{\partial E_y}{\partial y}+\frac{\partial E_z}{\partial z}=0\qquad(1.1.13)',r'\mu_0\epsilon_0\frac{\partial^2 E_x}{\partial t^2}=\left(\frac{\partial^2}{\partial x^2}+\frac{\partial^2}{\partial y^2}+\frac{\partial^2}{\partial z^2}\right)E_x'])
        slide('y 分量：对时间求导并消去磁场', ['在均匀无源自由空间中，对式（1.1.11b）两边求时间偏导。', '将式（1.1.12a）与（1.1.12c）代入，消去 Hₓ、Hᶻ 的时间导数。'], [r'\mu_0\epsilon_0\frac{\partial^2 E_y}{\partial t^2}=\mu_0\frac{\partial}{\partial z}\frac{\partial H_x}{\partial t}-\mu_0\frac{\partial}{\partial x}\frac{\partial H_z}{\partial t}',r'= -\frac{\partial}{\partial z}\left(\frac{\partial E_z}{\partial y}-\frac{\partial E_y}{\partial z}\right)+\frac{\partial}{\partial x}\left(\frac{\partial E_y}{\partial x}-\frac{\partial E_x}{\partial y}\right)'])
        slide('y 分量：利用电场散度为零', ['各场分量具有连续二阶偏导，因此混合偏导可以交换次序。', '对式（1.1.13）求 y 偏导，代入后整理得到（1.1.14b）。'], [r'\frac{\partial^2E_x}{\partial x\partial y}+\frac{\partial^2E_z}{\partial z\partial y}=-\frac{\partial^2E_y}{\partial y^2}',r'\mu_0\epsilon_0\frac{\partial^2 E_y}{\partial t^2}=\frac{\partial^2 E_y}{\partial x^2}+\frac{\partial^2 E_y}{\partial y^2}+\frac{\partial^2 E_y}{\partial z^2}',r'\left(\frac{\partial^2}{\partial x^2}+\frac{\partial^2}{\partial y^2}+\frac{\partial^2}{\partial z^2}-\mu_0\epsilon_0\frac{\partial^2}{\partial t^2}\right)E_y=0\quad(1.1.14b)'])
        slide('z 分量：对时间求导并消去磁场', ['对式（1.1.11c）两边求时间偏导。', '将式（1.1.12b）与（1.1.12a）代入，消去 Hᵧ、Hₓ 的时间导数。'], [r'\mu_0\epsilon_0\frac{\partial^2 E_z}{\partial t^2}=\mu_0\frac{\partial}{\partial x}\frac{\partial H_y}{\partial t}-\mu_0\frac{\partial}{\partial y}\frac{\partial H_x}{\partial t}',r'= -\frac{\partial}{\partial x}\left(\frac{\partial E_x}{\partial z}-\frac{\partial E_z}{\partial x}\right)+\frac{\partial}{\partial y}\left(\frac{\partial E_z}{\partial y}-\frac{\partial E_y}{\partial z}\right)'])
        slide('z 分量：利用电场散度为零', ['对式（1.1.13）求 z 偏导；交换连续混合偏导并代入。', 'Eₓ、Eᵧ、E_z 是电场分量；ε₀、μ₀ 为自由空间常数。'], [r'\frac{\partial^2E_x}{\partial x\partial z}+\frac{\partial^2E_y}{\partial y\partial z}=-\frac{\partial^2E_z}{\partial z^2}',r'\mu_0\epsilon_0\frac{\partial^2 E_z}{\partial t^2}=\frac{\partial^2 E_z}{\partial x^2}+\frac{\partial^2 E_z}{\partial y^2}+\frac{\partial^2 E_z}{\partial z^2}',r'\left(\frac{\partial^2}{\partial x^2}+\frac{\partial^2}{\partial y^2}+\frac{\partial^2}{\partial z^2}-\mu_0\epsilon_0\frac{\partial^2}{\partial t^2}\right)E_z=0\quad(1.1.14c)'])
        slide('三个电场分量的波动方程', ['三个方向的分量均满足相同形式的波动方程。'], [r'\left(\frac{\partial^2}{\partial x^2}+\frac{\partial^2}{\partial y^2}+\frac{\partial^2}{\partial z^2}-\mu_0\epsilon_0\frac{\partial^2}{\partial t^2}\right)E_x=0\qquad(1.1.14a)',r'\left(\frac{\partial^2}{\partial x^2}+\frac{\partial^2}{\partial y^2}+\frac{\partial^2}{\partial z^2}-\mu_0\epsilon_0\frac{\partial^2}{\partial t^2}\right)E_y=0\qquad(1.1.14b)',r'\left(\frac{\partial^2}{\partial x^2}+\frac{\partial^2}{\partial y^2}+\frac{\partial^2}{\partial z^2}-\mu_0\epsilon_0\frac{\partial^2}{\partial t^2}\right)E_z=0\qquad(1.1.14c)'])
        slide('电场波动方程', ['把三个分量合写成矢量方程；∇² 是拉普拉斯算符。', '它把空间分布的弯曲程度与电场随时间的二阶变化联系起来。', '这是无源均匀自由空间的时域方程；取单一角频率可化为亥姆霍兹方程。'], [r'\nabla^2=\frac{\partial^2}{\partial x^2}+\frac{\partial^2}{\partial y^2}+\frac{\partial^2}{\partial z^2}\qquad(1.1.15)',r'\nabla^2\mathbf E-\mu_0\epsilon_0\frac{\partial^2\mathbf E}{\partial t^2}=0\qquad(1.1.16)'])
        wave_animation()
        self.play(*[FadeOut(m) for m in list(self.mobjects)])

        slide('沿 z 方向传播的电场解', ['假设 E 只有 x 分量，且 Eₓ 只依赖 z 和 t。', 'E₀ 是振幅；k 是空间频率；ω 是角频率。'], [r'\mathbf E=\hat{\mathbf x}E_x(z,t)',r'\frac{\partial^2 E_x}{\partial z^2}-\mu_0\epsilon_0\frac{\partial^2 E_x}{\partial t^2}=0\qquad(1.1.17)',r'\mathbf E=\hat{\mathbf x}E_0\cos(kz-\omega t)\qquad(1.1.18)'])
        slide('代入波动方程', ['分别对 z 和 t 求二阶偏导，再代入式 1.1.17。', '非零振幅的余弦解要求系数为零，得到色散关系。'], [r'\frac{\partial^2E_x}{\partial z^2}=-k^2E_x,\qquad\frac{\partial^2E_x}{\partial t^2}=-\omega^2E_x',r'(-k^2+\mu_0\epsilon_0\omega^2)E_x=0',r'k^2=\omega^2\mu_0\epsilon_0\qquad(1.1.19)'])
        linked_wave(self)
        transverse_fields(self)
        slide('固定位置观察：时间周期与频率', ['固定 z = 0，观察电场随时间变化。', 'T 为时间周期，f 为每秒周期数，单位 Hz；ω 为角频率。'], [r'E_x(0,t)=E_0\cos\omega t',r'\omega T=2\pi,\quad f=\frac1T,\quad f=\frac{\omega}{2\pi}\qquad(1.1.20)'])
        phase_figure(self)
        frequency_figure(self)
        if self.lesson_part == 'introduction':
            return
        begin_part('1.1.1')
        if self.lesson_part == '1.1.1':
            self.play(FadeIn(title), FadeIn(rows)); self.wait(9)
            self.play(FadeOut(title), FadeOut(rows))
        slide('1.1.1 空间频率 k', ['固定 t = 0，考察电场随 z 的变化；λ 是波长。', '相位每增加 2π，波形在空间中重复一次。'], [r'E_x(z,0)=E_0\cos kz',r'k\lambda=2\pi,\qquad k=\frac{2\pi}{\lambda}\qquad(1.1.21)'])

        phase_figure(self, spatial=True)
        slide('空间频率的参考单位', ['K₀ 对应每米空间距离内变化一个周期。', 'k = 2K₀ 与 k = 3K₀ 分别对应每米两个和三个周期。'], [r'K_0=2\pi\,\mathrm{m}^{-1}\qquad(1.1.22)',r'k=K_0:\ \lambda=1\,\mathrm{m},\qquad k=2K_0:\ \lambda=0.5\,\mathrm{m}'])
        frequency_figure(self, spatial=True)
        slide('自由空间中的频率换算', ['令空间频率 k = A K₀，A 表示以 K₀ 为单位的数值。', 'c 为自由空间光速；ħ 为约化普朗克常数。'], [r'\lambda=\frac{1}{A}\,\mathrm m,\qquad f=3\times10^8 A\,\mathrm{Hz}',r'\hbar\omega\approx1.24\times10^{-6}A\,\mathrm{eV}'])
        slide('例 1.1.1：常用设备的工作频率', ['调幅收音机：535～1605 kHz；短波收音机：3～30 MHz。', '调频收音机：88～108 MHz；微波炉：2.45 GHz。', '这些设备的空间频率可由自由空间色散关系换算。'], [r'\frac{k}{K_0}=\frac{f}{3\times10^8\,\mathrm{Hz}},\qquad K_0=2\pi\,\mathrm m^{-1}',r'2.45\,\mathrm{GHz}\quad\longrightarrow\quad k\approx8.17K_0'])
        slide('例 1.1.1：导航、电视与卫星', ['机场导航：108～112 MHz。', '电视 2～4 频道：54～72 MHz；5～6 频道：76～88 MHz。', '电视 7～13 频道：174～216 MHz；14～83 频道：470～890 MHz。', '卫星下行：3.70～4.20 GHz；上行：5.925～6.425 GHz。'], [])
        slide('例 1.1.1：无线电频率换算', ['空间频率的数值由 k/K₀ = f/(3×10⁸ Hz) 计算。', 'K₀ = 2π m⁻¹；下面各范围均以 K₀ 为单位。', '导航频段下限 108 MHz 对应 0.360；原表印作 0.35。'], [r'\mathrm{AM}:\quad 535\!\sim\!1605\,\mathrm{kHz}\quad\to\quad(0.00178\!\sim\!0.00535)K_0',r'\mathrm{SW}:\quad 3\!\sim\!30\,\mathrm{MHz}\quad\to\quad(0.01\!\sim\!0.10)K_0',r'\mathrm{FM}:\quad 88\!\sim\!108\,\mathrm{MHz}\quad\to\quad(0.293\!\sim\!0.360)K_0',r'\mathrm{navigation}:\quad108\!\sim\!112\,\mathrm{MHz}\quad\to\quad(0.360\!\sim\!0.373)K_0'])
        slide('例 1.1.1：电视、微波和卫星频率换算', ['电视各频道、微波炉及卫星通信的频率，均用相同关系换算。', '下行和上行分别指卫星向地面、地面向卫星的通信。'], [r'\mathrm{TV}\;2\!\sim\!4:\ (0.18\!\sim\!0.24)K_0,\quad 5\!\sim\!6:\ (0.253\!\sim\!0.293)K_0',r'\mathrm{TV}\;7\!\sim\!13:\ (0.58\!\sim\!0.72)K_0,\quad 14\!\sim\!83:\ (1.57\!\sim\!2.97)K_0',r'\mathrm{microwave}:\quad2.45\,\mathrm{GHz}\to8.17K_0',r'\mathrm{satellite}:\quad \mathrm{downlink}\ (12.3\!\sim\!14)K_0,\quad \mathrm{uplink}\ (19.75\!\sim\!21.4)K_0'])
        heading=txt('图 1.1-5：电磁波谱段（示意）',31,BLUE_B).to_edge(UP)
        spectrum=VGroup(*[VGroup(RoundedRectangle(width=1.65,height=.8,corner_radius=.08,color=c),txt(n,21).move_to(ORIGIN)).arrange(ORIGIN) for n,c in [('无线电',BLUE_B),('微波',TEAL_B),('红外线',RED_B),('可见光',YELLOW),('紫外线',PURPLE_B),('X 射线',PINK),('γ 射线',WHITE)] ]).arrange(RIGHT,buff=.08)
        spectrum.scale_to_fit_width(12).shift(UP*.2)
        arrow=Arrow(LEFT*4.5,RIGHT*4.5,buff=0).next_to(spectrum,DOWN,buff=.5)
        caption=txt('频率、空间频率和光子能量增大；波长减小',23).next_to(arrow,DOWN)
        self.play(FadeIn(heading)); self.play(LaggedStart(*[FadeIn(x,shift=UP*.2) for x in spectrum],lag_ratio=.2),GrowArrow(arrow),FadeIn(caption),run_time=4); self.wait(5); self.play(*[FadeOut(m) for m in [heading,spectrum,arrow,caption]])
        spectrum_scales(self)
        slide('图 1.1-5：无线电频段的对数分级', ['按频率从低到高：ELF、SLF、ULF、VLF、LF、MF、HF。', '再依次为 VHF、UHF、SHF、EHF；相邻分界按十倍递增。', 'λ 是波长，f 是频率，k/K₀ 是空间频率的归一化数值。'], [r'3\,\mathrm{Hz}\to30\,\mathrm{Hz}\to300\,\mathrm{Hz}\to3\,\mathrm{kHz}\to30\,\mathrm{kHz}',r'\to300\,\mathrm{kHz}\to3\,\mathrm{MHz}\to30\,\mathrm{MHz}\to300\,\mathrm{MHz}',r'\to3\,\mathrm{GHz}\to30\,\mathrm{GHz}\to300\,\mathrm{GHz}'])
        # 图 1.1-5 的无线电部分使用十倍频程坐标，指针同时显示等价尺度。
        heading=txt('图 1.1-5：无线电频段与对数刻度',30,BLUE_B).to_edge(UP)
        names=['ELF','SLF','ULF','VLF','LF','MF','HF','VHF','UHF','SHF','EHF']
        x0=-5.75; step=1.04; y=.75
        rule=Line([x0,y,0],[x0+11*step,y,0],color=WHITE)
        ticks=VGroup(*[Line([x0+i*step,y-.09,0],[x0+i*step,y+.09,0],color=WHITE) for i in range(12)])
        bands=VGroup(*[Text(n,font_size=17,color=BLUE_B).move_to([x0+(i+.5)*step,y+.35,0]) for i,n in enumerate(names)])
        ticklabels=VGroup(*[MathTex(r'3\times10^{%d}'%i,font_size=16).move_to([x0+i*step,y-.33,0]) for i in range(12)])
        unit=txt('频率 f（Hz）：每格增加 10 倍',21).next_to(ticklabels,DOWN,buff=.18)
        kform=MathTex(r'k/K_0=f/(3\times10^8\,\mathrm{Hz})',font_size=28).move_to([0,-.85,0])
        lform=MathTex(r'\lambda=c/f,\qquad \hbar\omega=h f',font_size=28).move_to([0,-1.45,0])
        expl=txt('同一位置对应频率、空间频率、波长与光子能量',22).to_edge(DOWN)
        pos=ValueTracker(0)
        cursor=always_redraw(lambda:Arrow([x0+pos.get_value()*step,1.85,0],[x0+pos.get_value()*step,y+.09,0],buff=0,color=YELLOW))
        self.play(FadeIn(heading),Create(rule),Create(ticks),FadeIn(bands),FadeIn(ticklabels),FadeIn(unit),FadeIn(kform),FadeIn(lform),FadeIn(expl),GrowArrow(cursor))
        self.play(pos.animate.set_value(11),run_time=10,rate_func=linear); self.wait(4)
        cursor.clear_updaters(); self.play(*[FadeOut(m) for m in list(self.mobjects)])
        slide('波谱各量的换算过程', ['A 是 k/K₀ 的数值；K₀ 是每米一个空间周期对应的波数。', 'c 为光速，h 为普朗克常数，ℏ = h/(2π)，eV 是能量单位。', '频率增加时，波长按反比减小，光子能量按正比增加。'], [r'k=AK_0=2\pi A\,\mathrm{m}^{-1},\quad k=2\pi/\lambda\quad\Rightarrow\quad\lambda=1/A\,\mathrm m',r'f=c/\lambda\simeq3\times10^8A\,\mathrm{Hz}',r'\hbar\omega=hf\simeq1.24\times10^{-6}A\,\mathrm{eV}'])
        slide('从焦耳换算为电子伏特', [
            '基本电荷的电量为 e，电荷 e 经过 1 V 电位差获得的能量为 1 eV。',
            '先在焦耳单位中计算 ℏck，再除以每电子伏特对应的焦耳数。'
        ], [r'\hbar\simeq1.05\times10^{-34}\,\mathrm{J\,s},\qquad 1\,\mathrm{eV}\simeq1.60\times10^{-19}\,\mathrm J',
            r'E_{\mathrm{ph}}=\hbar\omega=\hbar cAK_0\simeq1.98\times10^{-25}A\,\mathrm J',
            r'E_{\mathrm{ph}}\simeq\frac{1.98\times10^{-25}}{1.60\times10^{-19}}A\,\mathrm{eV}\simeq1.24\times10^{-6}A\,\mathrm{eV}'])
        slide('相速和相位时延', ['跟踪同一相位：令 kz − ωt 为常数。', '对时间求导，得到相速；自由空间中相速等于光速 c。'], [r'kz-\omega t=\mathrm{constant}\quad\Rightarrow\quad k\frac{dz}{dt}-\omega=0',r'v_p=\frac{dz}{dt}=\frac{\omega}{k}\qquad(1.1.23)',r'c=\frac{1}{\sqrt{\mu_0\epsilon_0}}'])
        phase_snapshots(self)
        slide('相位时延', [
            'Λₚ 是传播单位距离所需的时间，为相速 vₚ 的倒数，单位 s/m。',
            '式（1.1.24）原印式在 k/ω 与根式之间缺等号。两项的量纲均为 s/m。',
            '由式（1.1.19）取正向传播的波数，得以下等号链。自由空间传播 1 m 约需 3.33 ns。'
        ], [r'\Lambda_p=\frac1{v_p}=\frac{k}{\omega}=\sqrt{\mu_0\epsilon_0}\qquad(1.1.24)',
            r'\Lambda_p=\frac{1}{c}\approx3.33\times10^{-9}\,\mathrm{s/m}'])
        slide('史料  从麦克斯韦方程到电磁波实验', [
            '麦克斯韦（1831—1879）于 1873 年出版《电磁通论》。',
            '海维赛德将方程改写为矢量形式，赫兹于 1888 年以实验证实电磁波。',
            '电磁理论后来用于广播、通信、雷达和遥感；1905 年的狭义相对论进一步揭示其结构。'
        ], [])
        if self.lesson_part == '1.1.1':
            return

        begin_part('1.1.2')
        if self.lesson_part == '1.1.2':
            self.play(FadeIn(title), FadeIn(rows)); self.wait(9)
            self.play(FadeOut(title), FadeOut(rows))
        slide('1.1.2 矢量分析与边界条件', ['矢量既有大小也有方向；单位矢量长度为 1。', '相加使用平行四边形法则，相减等于加上反向矢量。'], [r'\mathbf A=\hat{\mathbf a}A,\qquad \mathbf A-\mathbf B=\mathbf A+(-\mathbf B)'])
        vector_add_subtract(self)
        slide('标积、叉积及分量', ['θ 是 A 与 B 之间的夹角；标积是标量。', '叉积的大小等于平行四边形的面积。'], [r'\mathbf A\cdot\mathbf B=AB\cos\theta,\qquad |\mathbf A\times\mathbf B|=AB\sin\theta',r'\mathbf A=\hat{\mathbf x}A_x+\hat{\mathbf y}A_y+\hat{\mathbf z}A_z',r'\mathbf A\cdot\mathbf B=A_xB_x+A_yB_y+A_zB_z'])
        cross_projection(self)
        slide('直角坐标基底与位置矢量', [
            'x̂、ŷ、ẑ 分别沿三条坐标轴的正向，构成右手正交单位基底。',
            '同向基矢的点积为 1，不同基矢的点积为 0。两矢量沿同一基底投影后逐分量相乘并相加。',
            '以 x、y、z 为分量的矢量 r 从原点指向观察点。'
        ], [r'\hat{\mathbf x}=\hat{\mathbf y}\times\hat{\mathbf z},\quad\hat{\mathbf y}=\hat{\mathbf z}\times\hat{\mathbf x},\quad\hat{\mathbf z}=\hat{\mathbf x}\times\hat{\mathbf y}',
            r'\mathbf r=x\hat{\mathbf x}+y\hat{\mathbf y}+z\hat{\mathbf z}',
            r'\mathbf A\cdot\mathbf B=\sum_{i,j}A_iB_j\,\hat{\mathbf e}_i\cdot\hat{\mathbf e}_j=\sum_i A_iB_i'])
        slide('叉积的分量展开与张量积', [
            '叉积按分配律展开；同轴基矢的叉积为零，交换两因子时改变符号。',
            '并写 AB 表示二阶张量积，分量是 AᵢBⱼ；矢量 A、B 各是一阶张量。',
            '矢量运算中只有对标量的除法，B/A 与 1/A 在这里没有定义。'
        ], [r'\mathbf A\times\mathbf B=\begin{vmatrix}\hat{\mathbf x}&\hat{\mathbf y}&\hat{\mathbf z}\\A_x&A_y&A_z\\B_x&B_y&B_z\end{vmatrix}',
            r'(\mathbf A\times\mathbf B)_x=A_yB_z-A_zB_y,\qquad (\mathbf A\otimes\mathbf B)_{ij}=A_iB_j'])
        slide('三重积恒等式', ['将叉积写成分量并展开，可得到下面两个恒等式。', '圆点是标积，叉号是叉积；运算顺序不可随意更换。'], [r'\mathbf C\cdot(\mathbf A\times\mathbf B)=\mathbf A\cdot(\mathbf B\times\mathbf C)=\mathbf B\cdot(\mathbf C\times\mathbf A)\quad(1.1.25)',r'\mathbf C\times(\mathbf A\times\mathbf B)=\mathbf A(\mathbf C\cdot\mathbf B)-(\mathbf C\cdot\mathbf A)\mathbf B\quad(1.1.26)'])
        slide('标量三重积：行列式与循环置换', ['A、B、C 均为矢量；下标 x、y、z 表示直角坐标分量。', '标量三重积等于三个矢量张成的有向体积；循环置换保持符号。'], [r'\mathbf C\cdot(\mathbf A\times\mathbf B)=\begin{vmatrix}C_x&C_y&C_z\\A_x&A_y&A_z\\B_x&B_y&B_z\end{vmatrix}',r'\mathbf C\cdot(\mathbf A\times\mathbf B)=\mathbf A\cdot(\mathbf B\times\mathbf C)=\mathbf B\cdot(\mathbf C\times\mathbf A)\quad(1.1.25)'])
        slide('标量三重积：按分量逐项展开', ['Aᵢ、Bᵢ、Cᵢ 是三个矢量在直角坐标轴上的分量。', '依次取叉积的 x、y、z 分量，再与 C 的对应分量相乘。', '重新组合相同乘积可看出循环置换不改变结果。'], [r'\mathbf A\times\mathbf B=\hat{\mathbf x}(A_yB_z-A_zB_y)+\hat{\mathbf y}(A_zB_x-A_xB_z)+\hat{\mathbf z}(A_xB_y-A_yB_x)',r'\mathbf C\cdot(\mathbf A\times\mathbf B)=C_x(A_yB_z-A_zB_y)+C_y(A_zB_x-A_xB_z)+C_z(A_xB_y-A_yB_x)',r'=\mathbf A\cdot(\mathbf B\times\mathbf C)=\mathbf B\cdot(\mathbf C\times\mathbf A)\quad(1.1.25)'])
        slide('矢量三重积：逐分量推导', ['i、j、k、l、m 为坐标指标；重复指标从 1 到 3 求和。', 'δᵢⱼ 是克罗内克符号，εᵢⱼₖ 是列维-奇维塔符号。'], [r'[\mathbf C\times(\mathbf A\times\mathbf B)]_i=\epsilon_{ijk}C_j\epsilon_{klm}A_lB_m',r'\epsilon_{ijk}\epsilon_{klm}=\delta_{il}\delta_{jm}-\delta_{im}\delta_{jl}',r'=A_i(C_jB_j)-B_i(C_jA_j)',r'\mathbf C\times(\mathbf A\times\mathbf B)=\mathbf A(\mathbf C\cdot\mathbf B)-(\mathbf C\cdot\mathbf A)\mathbf B\quad(1.1.26)'])
        slide('标量的梯度与电位', ['Φ 是标量电位；梯度指向标量增加最快的方向。', '静电场指向电位降低的方向，负号表示方向相反。'], [r'\nabla\Phi=\hat{\mathbf x}\frac{\partial\Phi}{\partial x}+\hat{\mathbf y}\frac{\partial\Phi}{\partial y}+\hat{\mathbf z}\frac{\partial\Phi}{\partial z}\quad(1.1.27)',r'\mathbf E=-\nabla\Phi\qquad(1.1.28)'])
        slide('梯度与电场分量', ['Φ 是随位置变化的电位，单位 V；x、y、z 为位置坐标。', '∂Φ/∂x 是固定 y、z 时电位沿 x 方向的变化率。', '电场各分量是相应方向电位变化率的负值，单位 V/m。'], [r'd\Phi=\frac{\partial\Phi}{\partial x}dx+\frac{\partial\Phi}{\partial y}dy+\frac{\partial\Phi}{\partial z}dz',r'\nabla\Phi=\hat{\mathbf x}\frac{\partial\Phi}{\partial x}+\hat{\mathbf y}\frac{\partial\Phi}{\partial y}+\hat{\mathbf z}\frac{\partial\Phi}{\partial z}\quad(1.1.27)',r'\mathbf E=-\nabla\Phi\quad(1.1.28),\qquad E_x=-\frac{\partial\Phi}{\partial x},\ E_y=-\frac{\partial\Phi}{\partial y},\ E_z=-\frac{\partial\Phi}{\partial z}'])
        slide('例 1.1.2  沿 z 方向的电位差', [
            '静电位的微小变化等于沿位移的电场线积分取负。若位移只沿 z，只有 E_z 参与。',
            'dl 是位移矢量，dz 是沿 z 的有符号位移。电位下降时 E_z 为正。'
        ], [r'd\Phi=-\mathbf E\cdot d\mathbf l,\qquad d\mathbf l=\hat{\mathbf z}\,dz',
            r'd\Phi=-E_z\,dz\quad\Longrightarrow\quad E_z=-\left.\frac{\partial\Phi}{\partial z}\right|_{x,y}'])
        potential_gradient(self)
        slide('矢量场的散度', ['Dₓ、Dᵧ、D_z 是电位移在三个方向的分量。', '微小体积各面流出通量之和除以体积，取极限得到散度。'], [r'\nabla\cdot\mathbf D=\frac{\partial D_x}{\partial x}+\frac{\partial D_y}{\partial y}+\frac{\partial D_z}{\partial z}\quad(1.1.29)'])
        def flux_figure(title, boundary=False):
            h=txt(title,30,BLUE_B).to_edge(UP)
            o=LEFT*2+DOWN*.9
            ex=np.array([-.75,-.42,0]); ey=np.array([1.,0.,0]); ez=np.array([0.,1.,0])
            def cube(c,ax,ay,az,color=WHITE):
                pts=[c,c+ax,c+ay,c+ax+ay,c+az,c+ax+az,c+ay+az,c+ax+ay+az]
                edges=[(0,1),(0,2),(0,4),(1,3),(1,5),(2,3),(2,6),(3,7),(4,5),(4,6),(5,7),(6,7)]
                return VGroup(*[Line(pts[i],pts[j],color=color,stroke_width=2.5) for i,j in edges])
            if '1.1-12' in title:
                left=cube(o-1.2*ey,1.1*ex,1.2*ey,1.3*ez)
                right=cube(o,1.1*ex,1.2*ey,1.3*ez)
                shared=o+.55*ex+.65*ez
                plus=Arrow(shared-.7*ey,shared+.12*ey,buff=0,color=BLUE_B)
                minus=Arrow(shared+.7*ey,shared-.12*ey,buff=0,color=YELLOW)
                note=txt('公共面的外法向相反；同一场的通量相互抵消',23).to_edge(DOWN)
                self.play(FadeIn(h),Create(left),Create(right),FadeIn(note)); self.play(GrowArrow(plus),GrowArrow(minus)); self.wait(2)
                self.play(FadeOut(plus),FadeOut(minus)); self.wait(3)
            elif boundary:
                plane=Polygon(o-2*ey-1.5*ex,o+3*ey-1.5*ex,o+3*ey+1.5*ex,o-2*ey+1.5*ex,fill_color=BLUE,fill_opacity=.18,stroke_color=BLUE_B)
                c=o-.5*ex-.6*ey-.55*ez
                box=cube(c,1*ex,1.2*ey,1.1*ez)
                up=Arrow(o+.55*ez,o+1.4*ez,buff=0,color=YELLOW)
                down=Arrow(o-.55*ez,o-1.4*ez,buff=0,color=GREEN)
                labels=VGroup(txt('区域 1',22),txt('区域 2',22),txt('界面',22,BLUE_B)).arrange(DOWN,buff=.6).shift(RIGHT*3)
                note=txt('高度趋零时，侧面通量趋零；只保留上下表面',23).to_edge(DOWN)
                self.play(FadeIn(h),FadeIn(plane),Create(box),GrowArrow(up),GrowArrow(down),FadeIn(labels),FadeIn(note))
                self.play(box.animate.stretch(.18,1,about_point=o),up.animate.shift(DOWN*.45),down.animate.shift(UP*.45),run_time=3); self.wait(4)
            else:
                ax=Arrow(o-1.5*ex-1.4*ey,o+2*ex-1.4*ey,buff=0,color=GREY_B)
                ay=Arrow(o-1.5*ex-1.4*ey,o-1.5*ex+2.5*ey,buff=0,color=GREY_B)
                az=Arrow(o-1.5*ex-1.4*ey,o-1.5*ex-1.4*ey+3*ez,buff=0,color=GREY_B)
                box=cube(o,1.2*ex,1.5*ey,1.5*ez)
                labs=VGroup(MathTex(r'\Delta x'),MathTex(r'\Delta y'),MathTex(r'\Delta z')).arrange(DOWN,buff=.3).shift(RIGHT*2.7)
                arrows=VGroup(Arrow(o+.6*ex+.75*ey+1.5*ez,o+.6*ex+.75*ey+2.25*ez,buff=0,color=YELLOW),Arrow(o+.6*ex+.75*ey,o+.6*ex+.75*ey-.7*ez,buff=0,color=BLUE_B))
                note=txt('相对两个面的外法向相反；各对面通量之差相加',23).to_edge(DOWN)
                self.play(FadeIn(h),Create(ax),Create(ay),Create(az),Create(box),FadeIn(labs),FadeIn(note)); self.play(LaggedStart(*[GrowArrow(a) for a in arrows],lag_ratio=.3)); self.wait(5)
            self.play(*[FadeOut(m) for m in list(self.mobjects)])
        divergence_box(self)
        slide('由微元得到散度', ['Δx、Δy、Δz 是微元边长；各对相反面的通量相减。', '将通量和除以 ΔV = ΔxΔyΔz，再令各边长趋于零。'], [r'\nabla\cdot\mathbf D=\lim_{\Delta V\to0}\frac{\Delta y\Delta z\,\Delta D_x+\Delta z\Delta x\,\Delta D_y+\Delta x\Delta y\,\Delta D_z}{\Delta x\Delta y\Delta z}\quad(1.1.30)'])
        slide('相对面的电通量差', [
            '令 x± = x₀ ± Δx/2，y± = y₀ ± Δy/2，z± = z₀ ± Δz/2。正负面的面积相等，外法向相反。',
            'Φᵢ 为一对相对面的净通量。以体积 ΔV 除各通量后，每项只剩沿对应方向的差商。'
        ], [r'\Phi_x=\Delta y\Delta z\,[D_x(x_+,y_0,z_0)-D_x(x_-,y_0,z_0)]',
            r'\Phi_y=\Delta z\Delta x\,[D_y(x_0,y_+,z_0)-D_y(x_0,y_-,z_0)]',
            r'\Phi_z=\Delta x\Delta y\,[D_z(x_0,y_0,z_+)-D_z(x_0,y_0,z_-)]',
            r'\lim_{\Delta V\to0}\frac{\Phi_x+\Phi_y+\Phi_z}{\Delta V}=\partial_xD_x+\partial_yD_y+\partial_zD_z'])
        slide('散度的通量定义', ['ΔS 是包围 ΔV 的闭合表面；dS 的方向向外。', '净流出通量与体积之比的极限就是散度。'], [r'\nabla\cdot\mathbf D=\lim_{\Delta V\to0}\frac{\iint_{\Delta S}d\mathbf S\cdot\mathbf D}{\Delta V}\quad(1.1.31)'])
        boundary_pillbox(self)
        slide('法向跳变：扁盒极限', ['令扁盒的高度 Δz 趋于零，保留界面两侧的法向通量。', 'z₀ 为界面位置；上、下两面的横向坐标均为 x₀、y₀。'], [r'\nabla\cdot\mathbf D=\lim_{\Delta z\to0}\frac{D_z(x_0,y_0,z_0+\Delta z/2)-D_z(x_0,y_0,z_0-\Delta z/2)}{\Delta z}\quad(1.1.32)'])
        slide('电位移的法向边界条件', [
            '令 z± = z₀ ± Δz/2。正侧采样落在区域 1，负侧落在区域 2。ŝ 由 2 指向 1。',
            '把式（1.1.3）代入（1.1.32）并乘以厚度。ρ̄ 为厚度内的平均体电荷密度。',
            'ρ 有界时右端趋零。集中在界面的电荷可保留非零的 ρₛ，单位 C/m²。'
        ], [r'\lim_{\Delta z\to0}[D_z(x_0,y_0,z_+)-D_z(x_0,y_0,z_-)]=\lim_{\Delta z\to0}\bar\rho\,\Delta z\quad(1.1.33)',
            r'\rho_s=\lim_{\Delta z\to0}\int_{z_-}^{z_+}\rho(x_0,y_0,z)\,dz=\lim_{\Delta z\to0}\bar\rho\,\Delta z',
            r'D_{1z}-D_{2z}=\rho_s\quad(1.1.34),\qquad\hat{\mathbf s}\cdot(\mathbf D_1-\mathbf D_2)=\rho_s\quad(1.1.35)'])
        slide('没有面电荷与磁荷时', ['无表面电荷时，D 的法向分量连续。', '磁场无磁荷，因此 B 的法向分量连续。'], [r'D_{1z}-D_{2z}=0\quad(1.1.36),\quad\hat{\mathbf s}\cdot(\mathbf D_1-\mathbf D_2)=0\quad(1.1.37)',r'B_{1z}-B_{2z}=0\quad(1.1.38),\quad\hat{\mathbf s}\cdot(\mathbf B_1-\mathbf B_2)=0\quad(1.1.39)'])
        divergence_theorem(self)
        slide('例 1.1.3  散度定理与电荷', ['S 是 V 的闭合外边界，dS 沿外法向。', '先用式（1.1.40），再代入式（1.1.3）。把体电荷密度 ρ 在 V 内积分，得到总电荷 q。'], [r'\iint_S\mathbf D\cdot d\mathbf S=\iiint_V\nabla\cdot\mathbf D\,dV=\iiint_V\rho\,dV=q\quad(1.1.41)'])
        gauss_charge(self)
        slide('旋度：局部环流', ['旋度是矢量；沿某法向的分量等于单位面积环流的极限。', '表面矢量指向外法线，方向与环流按右手定则对应。'], [r'\nabla\times\mathbf H=(\hat{\mathbf x}\partial_x+\hat{\mathbf y}\partial_y+\hat{\mathbf z}\partial_z)\times\mathbf H\quad(1.1.42)'])
        slide('旋度的微元展开', [
            'x±、y±、z± 分别为微元中心沿三轴加减半边长的位置。',
            'ΔᵢH 是 i 方向正、负面中心的磁场矢量之差，正、负外法向分别为 ±î。'
        ], [r'\Delta_x\mathbf H=\mathbf H(x_+,y_0,z_0)-\mathbf H(x_-,y_0,z_0)',
            r'\Delta_y\mathbf H=\mathbf H(x_0,y_+,z_0)-\mathbf H(x_0,y_-,z_0)',
            r'\Delta_z\mathbf H=\mathbf H(x_0,y_0,z_+)-\mathbf H(x_0,y_0,z_-)'])
        slide('将磁场面差除以微元体积', [
            '各面贡献为面积乘以外法向与该面的 H 的叉积。把相对两面相加，负法向给出差号。',
            '三个面积依次是 ΔyΔz、ΔzΔx、ΔxΔy。最后除以 ΔV 并取极限。'
        ], [r'\Delta y\Delta z\,[\hat{\mathbf x}\times\mathbf H(x_+,y_0,z_0)-\hat{\mathbf x}\times\mathbf H(x_-,y_0,z_0)]=\Delta y\Delta z\,\hat{\mathbf x}\times\Delta_x\mathbf H',
            r'\nabla\times\mathbf H=\lim_{\Delta V\to0}\frac{\Delta y\Delta z\,\hat{\mathbf x}\times\Delta_x\mathbf H+\Delta z\Delta x\,\hat{\mathbf y}\times\Delta_y\mathbf H+\Delta x\Delta y\,\hat{\mathbf z}\times\Delta_z\mathbf H}{\Delta V}\quad(1.1.43)'])
        slide('旋度的积分形式', ['ΔS 是包围 ΔV 的闭合表面，dS 指向外法线。', '将微元相加，内部公共面的贡献抵消，保留外表面。'], [r'\nabla\times\mathbf H=\lim_{\Delta V\to0}\frac{\iint_{\Delta S}d\mathbf S\times\mathbf H}{\Delta V}\quad(1.1.44)',r'\iiint_V dV\,\nabla\times\mathbf H=\iint_S d\mathbf S\times\mathbf H\quad(1.1.45)'])
        slide('边界两侧磁场的极限', [
            'z± = z₀ ± Δz/2，磁场的采样点固定在同一法线上；式中省写 x₀、y₀。',
            '把安培定律切向分量跨厚度积分。右侧的 D 时间导数与 J 分量取厚度平均值。'
        ], [r'\lim_{\Delta z\to0}[-H_y(z_+)+H_y(z_-)]=\lim_{\Delta z\to0}\Delta z\,\overline{(\partial_tD_x+J_x)}',
            r'\lim_{\Delta z\to0}[H_x(z_+)-H_x(z_-)]=\lim_{\Delta z\to0}\Delta z\,\overline{(\partial_tD_y+J_y)}\quad(1.1.46)'])
        slide('表面电流与切向跳变的来源', ['z 轴法向由区域 2 指向区域 1。', '有限的位移电流乘以厚度趋零；电流密度可能集中于界面。', 'Jₛ 的 x、y 分量分别来自 JₓΔz、JᵧΔz 的极限。'], [r'\hat{\mathbf z}\times(\mathbf H_1-\mathbf H_2)=-(H_{1y}-H_{2y})\hat{\mathbf x}+(H_{1x}-H_{2x})\hat{\mathbf y}',r'\mathbf J_s=J_{sx}\hat{\mathbf x}+J_{sy}\hat{\mathbf y}'])
        slide('切向边界条件的分量来源', ['界面近似为 z = z₀，区域 1 在上方；ŝ 指向区域 1。', '对安培定律的 x、y 分量分别沿界面法向积分。', '有界的切向导数和位移电流乘以趋零厚度后消失；面电流可保持有限。'], [r'(\nabla\times\mathbf H)_x=\partial_yH_z-\partial_zH_y=J_x+\partial_tD_x',r'-\int_{z_-}^{z_+}\partial_zH_y\,dz\to-H_{1y}+H_{2y}=J_{sx}',r'\int_{z_-}^{z_+}\partial_zH_x\,dz\to H_{1x}-H_{2x}=J_{sy}'])
        slide('磁场切向边界条件', ['令跨界面微元高度趋零；Jₛ 是表面电流密度，单位 A/m。', '法向从区域 2 指向区域 1；有限位移电流项随高度消失。'], [r'\mathbf J_s=\lim_{\Delta z\to0}\mathbf J\Delta z\quad(1.1.47)',r'-H_{1y}+H_{2y}=J_{sx},\quad H_{1x}-H_{2x}=J_{sy}\quad(1.1.48)',r'\hat{\mathbf s}\times(\mathbf H_1-\mathbf H_2)=\mathbf J_s\quad(1.1.49)'])
        slide('无面电流时的切向连续性', ['在式（1.1.48）和（1.1.49）令 Jₛ 为零，磁场的切向分量连续。'], [
            r'H_{1y}=H_{2y},\ H_{1x}=H_{2x}\quad(1.1.50),\quad\hat{\mathbf s}\times(\mathbf H_1-\mathbf H_2)=0\quad(1.1.51)'])
        slide('由法拉第定律得到电场的切向连续性', [
            '分别沿厚度积分法拉第定律的 x、y 分量。磁场时间导数和切向电场导数有界。',
            '取厚度趋零，只有跨界面的 z 导数留下两侧取值差。ŝ = ẑ，叉积保留切向差。'
        ], [r'\partial_yE_z-\partial_zE_y=-\partial_t B_x,\qquad\partial_zE_x-\partial_xE_z=-\partial_t B_y',
            r'-\int_{z_-}^{z_+}\partial_zE_y\,dz\to-E_{1y}+E_{2y}=0,\quad\int_{z_-}^{z_+}\partial_zE_x\,dz\to E_{1x}-E_{2x}=0',
            r'E_{1y}=E_{2y},\ E_{1x}=E_{2x}\quad(1.1.52),\quad\hat{\mathbf s}\times(\mathbf E_1-\mathbf E_2)=0\quad(1.1.53)'])
        slide('直角坐标中的旋度', [
            '行列式第一行为单位矢量，第二行为偏导，第三行为 H 的三个分量。按第一行展开，符号为正、负、正。'
        ], [r'\nabla\times\mathbf H=\begin{vmatrix}\hat{\mathbf x}&\hat{\mathbf y}&\hat{\mathbf z}\\\partial_x&\partial_y&\partial_z\\H_x&H_y&H_z\end{vmatrix}',
            r'=\hat{\mathbf x}(\partial_yH_z-\partial_zH_y)+\hat{\mathbf y}(\partial_zH_x-\partial_xH_z)+\hat{\mathbf z}(\partial_xH_y-\partial_yH_x)\quad(1.1.54)'])
        slide('由六个面得到三个旋度分量', ['ΔᵢHⱼ 是 H 的 j 分量在 i 方向正、负两面之差。', '每个分量包含两组相反面上的四项；合计对应六个面。'], [r'\begin{aligned}\nabla\times\mathbf H=\lim_{\Delta V\to0}\frac{1}{\Delta V}\Big[&\hat{\mathbf x}(\Delta x\Delta z\,\Delta_yH_z-\Delta x\Delta y\,\Delta_zH_y)\\ &+\hat{\mathbf y}(\Delta x\Delta y\,\Delta_zH_x-\Delta y\Delta z\,\Delta_xH_z)\\ &+\hat{\mathbf z}(\Delta y\Delta z\,\Delta_xH_y-\Delta x\Delta z\,\Delta_yH_x)\Big]\quad(1.1.55)\end{aligned}'])
        slide('从面差到旋度的 z 分量', ['先取式（1.1.55）沿 z 方向的分量，再用 ΔV = ΔxΔyΔz 约去边长。', 'Hᵧ 在 x 方向的变化与 Hₓ 在 y 方向的变化方向相反。'], [r'(\nabla\times\mathbf H)_z=\lim_{\Delta x,\Delta y\to0}\left(\frac{\Delta_x H_y}{\Delta x}-\frac{\Delta_y H_x}{\Delta y}\right)',r'(\nabla\times\mathbf H)_z=\frac{\partial H_y}{\partial x}-\frac{\partial H_x}{\partial y}'])
        stokes_figures(self)
        slide('从局部环流到曲面环流', ['对每个足够小的面元，环流除以面积趋于旋度的法向分量。', '相邻面元的公共边沿相反方向经过，积分互相抵消。', 'C 是曲面外边界，其方向与法向满足右手定则。'], [r'(\nabla\times\mathbf H)\cdot\hat{\mathbf n}\simeq\frac{1}{\Delta S_i}\oint_{C_i}\mathbf H\cdot d\mathbf l',r'\sum_i(\nabla\times\mathbf H)_i\cdot\hat{\mathbf n}_i\,\Delta S_i\simeq\sum_i\oint_{C_i}\mathbf H\cdot d\mathbf l',r'\iint_S(\nabla\times\mathbf H)\cdot d\mathbf S=\oint_C\mathbf H\cdot d\mathbf l\quad(1.1.56)'])
        slide('斯托克斯定理', ['将开放曲面 S 分成许多小面元，各公共边的环流抵消。', 'C 是 S 的边界；其方向与面积法向符合右手定则。'], [r'\iint_S d\mathbf S\cdot(\nabla\times\mathbf H)=\oint_C d\mathbf l\cdot\mathbf H\quad(1.1.56)'])
        slide('从微分形式到固定闭合回路的积分', [
            '取 A 为固定曲面，C 为其固定边界。dS 为有向面积元，dl 按右手定则定向。',
            '将式（1.1.2）代入式（1.1.56）。曲面和法向不随时间变，因此可把时间导数移到积分号外。'
        ], [r'\oint_C\mathbf E\cdot d\mathbf l=\iint_A(\nabla\times\mathbf E)\cdot d\mathbf S=-\iint_A\partial_t\mathbf B\cdot d\mathbf S',
            r'-\iint_A\partial_t\mathbf B\cdot d\mathbf S=-\frac{d}{dt}\iint_A\mathbf B\cdot d\mathbf S'])
        slide('例 1.1.4：法拉第定律的积分形式', ['对法拉第定律在由 C 围成的开放曲面 A 上积分。', '按斯托克斯定理，左侧化为沿边界 C 的电场环流。', '印刷式右侧写为 ∇×B；与法拉第定律及量纲不符，应使用 B。'], [r'\oint_C d\mathbf l\cdot\mathbf E=-\frac{\partial}{\partial t}\iint_A d\mathbf S\cdot(\nabla\times\mathbf B)\quad(1.1.57)',r'\oint_C d\mathbf l\cdot\mathbf E=-\frac{\partial}{\partial t}\iint_A d\mathbf S\cdot\mathbf B'])
        slide('电动势与楞次定律', ['Fₑₘ 是电场沿闭合回路 C 的线积分；Ψ 是磁通。', '负号表示感应电动势的作用阻碍磁通的变化。'], [r'F_{em}=\oint_C d\mathbf l\cdot\mathbf E=-\frac{d\Psi}{dt}\quad(1.1.58)'])
        linked_faraday(self)
        slide('磁通的定义', ['印刷式的被积量写为 ∇×B；磁通应由 B 穿过曲面求得。', 'A 是回路 C 围成的曲面，dS 是有向面积元。'], [r'\Psi=\iint_A d\mathbf S\cdot(\nabla\times\mathbf B)\quad(1.1.59)',r'\Psi=\iint_A\mathbf B\cdot d\mathbf S'])
        induction_animation()
        slide('电压与感应电动势', ['Vₐᵦ 是沿指定路径从 a 到 b 的电场线积分；dl 是沿该方向的线元。', '静电场中可用电位差 Φₐ − Φᵦ 表示。Vₐᵦ 为正时，a 的电位比 b 高。', '在固定闭合回路上，各段电压的代数和等于 −dΨ/dt。磁通变化率为零时，才可令代数和为零。'], [r'V_{ab}=\int_a^b d\mathbf l\cdot\mathbf E\quad(1.1.60)',r'd\Phi=-\mathbf E\cdot d\mathbf l\quad\Rightarrow\quad V_{ab}=\Phi_a-\Phi_b\qquad(\text{static})',r'\oint_C\mathbf E\cdot d\mathbf l=-\frac{d\Psi}{dt}'])
        def circuit_figure(emf):
            double_turn = emf == 20
            h=txt(f'图 1.1-{16 if double_turn else 15}  变化磁通与电压表读数',30,BLUE_B).to_edge(UP)
            left=-3.2; right=.1; top=1.0; bot=-1.7
            wires=VGroup(Line([left,top,0],[right,top,0]))
            if emf==10:
                wires.add(Line([left,bot,0],[right,bot,0]))
            else:
                # 两匝串联：交叉处有跨线，不是电气连接点。
                il,ir=left+.55,right-.55
                crossx=(left+right)/2
                by=bot+.25
                wires.add(Line([left,bot,0],[crossx-.25,bot,0]),
                          Line([crossx-.25,bot,0],[crossx+.25,by,0]),
                          Line([crossx+.25,by,0],[ir,by,0]),
                          Line([ir,by,0],[ir,top-.60,0]),
                          Line([ir,top-.60,0],[il,top-.60,0]),
                          Line([il,top-.60,0],[il,by,0]),
                          Line([il,by,0],[crossx-.25,by,0]),
                          Line([crossx-.25,by,0],[crossx-.08,bot+.165,0]),
                          CubicBezier([crossx-.08,bot+.165,0],[crossx-.02,bot+.24,0],
                                      [crossx+.12,bot+.17,0],[crossx+.08,bot+.085,0]),
                          Line([crossx+.08,bot+.085,0],[crossx+.25,bot,0]),
                          Line([crossx+.25,bot,0],[right,bot,0]))
            lower_wire = wires[1:]
            resistors=VGroup(Rectangle(width=.28,height=.7,color=YELLOW).move_to([left,-.35,0]),Rectangle(width=.28,height=.7,color=YELLOW).move_to([right,-.35,0]))
            wires.add(Line([left,top,0],[left,0,0]),Line([left,-.7,0],[left,bot,0]),Line([right,top,0],[right,0,0]),Line([right,-.7,0],[right,bot,0]))
            # 点表示磁场指向画面外；图 1.1-16 的磁通仅位于内侧区域。
            field_strength=ValueTracker(.035)
            xs=np.linspace(left+.5,right-.5,5) if emf==10 else np.linspace(left+.75,right-.75,4)
            ys=np.linspace(bot+.35,top-.35,4) if emf==10 else np.linspace(bot+.5,top-.82,3)
            dots=always_redraw(lambda: VGroup(*[Dot([x,y,0],radius=field_strength.get_value(),color=BLUE_B) for x in xs for y in ys]))
            arrows=VGroup(Arrow([left+.5,top,0],[right-.5,top,0],buff=0,color=GREEN))
            if emf==20:
                arrows.add(Arrow([right-.12,bot,0],[crossx+.4,bot,0],buff=0,color=GREEN),
                           Arrow([crossx-.4,bot,0],[left+.12,bot,0],buff=0,color=GREEN))
                arrows.add(Arrow([il+.35,top-.60,0],[ir-.35,top-.60,0],buff=0,color=GREEN),
                           Arrow([ir-.12,bot+.25,0],[crossx+.35,bot+.25,0],buff=0,color=GREEN),
                           Arrow([crossx-.35,bot+.25,0],[il+.12,bot+.25,0],buff=0,color=GREEN))
            else:
                arrows.add(Arrow([right-.5,bot,0],[left+.5,bot,0],buff=0,color=GREEN))
            legend=VGroup(txt('R₂ = 7.5 Ω，R₁ = 2.5 Ω',21),txt('蓝点：增强阶段的外向磁场',21,BLUE_B),txt('绿箭头：该阶段的感应电流',21,GREEN_B),MathTex(r'|F_{em}|='+str(emf)+r'\,\mathrm{V},\quad I='+str(emf//10)+r'\,\mathrm{A}',font_size=25),txt(('V₁ = 2.5 V，V₂ = 7.5 V' if emf==10 else 'V₁ = 5 V，V₂ = 15 V'),21),txt(('V₃ = 2.5 V' if emf==10 else '|V₃| = 5 V，|V₄| = 10 V，V₅ = 20 V'),21)).arrange(DOWN,aligned_edge=LEFT,buff=.18)
            if legend.width>4.55: legend.scale_to_fit_width(4.55)
            legend.move_to([4.15,-.15,0])
            def meter(x,tag,left_side=False):
                circle=Circle(radius=.19,color=WHITE).move_to([x,-.35,0])
                label=MathTex(tag,font_size=20).move_to(circle)
                x0=left if left_side else right
                leads=VGroup(DashedLine([x0,top,0],[x,top,0]),DashedLine([x,top,0],[x,-.16,0]),DashedLine([x,-.54,0],[x,bot,0]),DashedLine([x,bot,0],[x0,bot,0]))
                return VGroup(leads,circle,label)
            meters=VGroup(meter(-4.15,'V_2',True),meter(.8,'V_1'),meter(1.45,'V_3'))
            # V3 的引线从左侧两节点沿回路外侧绕行至右侧电压表。
            v3=meters[2]; vx=1.45; high=top+.32; low=bot-.32
            v3[0].become(VGroup(DashedLine([left,top,0],[left,high,0]),DashedLine([left,high,0],[vx,high,0]),DashedLine([vx,high,0],[vx,-.16,0]),DashedLine([vx,-.54,0],[vx,low,0]),DashedLine([vx,low,0],[left,low,0]),DashedLine([left,low,0],[left,bot,0])))
            polarities=VGroup(*[VGroup(txt(top_sign,18).move_to([x,-.04,0]),txt(bottom_sign,18).move_to([x,-.68,0])) for x,top_sign,bottom_sign in [(-4.15,'−','+'),(.8,'+','−'),(1.45,'+','−')]])
            self.play(FadeIn(h),Create(wires),FadeIn(resistors),FadeIn(dots),FadeIn(legend))
            # 磁通增强与顺时针感应电流同时演示；运动点只表示电流方向。
            # 沿实际绘制的导线通过跨线弧段。
            circuit = VMobject()
            circuit.append_points(wires[0].get_points())
            circuit.append_points(Line([right,top,0],[right,bot,0]).get_points())
            for segment in reversed(lower_wire):
                circuit.append_points(segment.get_points()[::-1])
            circuit.append_points(Line([left,bot,0],[left,top,0]).get_points())
            moving=Dot(circuit.get_start(),radius=.075,color=GREEN_B)
            self.play(FadeIn(moving),LaggedStart(*[GrowArrow(a) for a in arrows],lag_ratio=.4))
            self.play(field_strength.animate(rate_func=linear).set_value(.075),MoveAlongPath(moving,circuit,rate_func=linear),run_time=5)
            self.play(FadeOut(moving))
            self.play(LaggedStart(*[FadeIn(m) for m in meters],lag_ratio=.35),FadeIn(polarities),run_time=3)
            if emf==20:
                # V4、V5 的引线连接同一对底部节点，但绕行路径不同。
                v4=Circle(radius=.18,color=GREEN_B).move_to([-1.5,-2.18,0])
                v5=Circle(radius=.18,color=YELLOW).move_to([-1.5,.72,0])
                leads4=VGroup(DashedLine([left,bot,0],[left,-2.18,0],color=GREEN_B),DashedLine([left,-2.18,0],[-1.68,-2.18,0],color=GREEN_B),DashedLine([-1.32,-2.18,0],[right,-2.18,0],color=GREEN_B),DashedLine([right,-2.18,0],[right,bot,0],color=GREEN_B))
                leads5=VGroup(DashedLine([left,bot,0],[left+.35,bot+.35,0],color=YELLOW),DashedLine([left+.35,bot+.35,0],[left+.35,.72,0],color=YELLOW),DashedLine([left+.35,.72,0],[-1.68,.72,0],color=YELLOW),DashedLine([-1.32,.72,0],[right-.35,.72,0],color=YELLOW),DashedLine([right-.35,.72,0],[right-.35,bot+.35,0],color=YELLOW),DashedLine([right-.35,bot+.35,0],[right,bot,0],color=YELLOW))
                labels=VGroup(MathTex(r'V_4',font_size=18).move_to(v4),MathTex(r'V_5',font_size=18).move_to(v5),txt('−',20).next_to(v4,LEFT,buff=.05),txt('+',20).next_to(v4,RIGHT,buff=.05),txt('+',20).next_to(v5,LEFT,buff=.05),txt('−',20).next_to(v5,RIGHT,buff=.05))
                self.play(Create(leads4),FadeIn(v4),Create(leads5),FadeIn(v5),FadeIn(labels),run_time=3); self.wait(3)
                loop_equations = [
                    MathTex(r'-V_4=10\,\mathrm V\quad\Rightarrow\quad V_4=-10\,\mathrm V',font_size=28,color=GREEN_B).move_to([0,-2.85,0]),
                    MathTex(r'V_5=2\times10\,\mathrm V=20\,\mathrm V',font_size=28,color=YELLOW).move_to([0,-2.85,0]),
                ]
                self.play(Indicate(lower_wire, scale_factor=1), Indicate(leads4, scale_factor=1), Write(loop_equations[0]), run_time=2)
                self.wait(4)
                self.play(Indicate(lower_wire, scale_factor=1), Indicate(leads5, scale_factor=1), TransformMatchingTex(*loop_equations), run_time=2)
            self.wait(7); self.play(*[FadeOut(m) for m in list(self.mobjects)])
        def meter_path_flux():
            h=txt('例 1.1.5：引线路径与环路积分',30,BLUE_B).to_edge(UP)
            left,right,top,bot=-3.4,-.45,1.,-1.35
            vx2,vx3=-4.45,.5
            wires=VGroup(Line([left,top,0],[right,top,0]),Line([right,top,0],[right,bot,0]),
                         Line([right,bot,0],[left,bot,0]),Line([left,bot,0],[left,top,0]))
            v2=VGroup(Line([left,bot,0],[vx2,bot,0]),Line([vx2,bot,0],[vx2,top,0]),Line([vx2,top,0],[left,top,0])).set_color(YELLOW)
            v3=VGroup(Line([left,top,0],[left,top+.4,0]),Line([left,top+.4,0],[vx3,top+.4,0]),
                      Line([vx3,top+.4,0],[vx3,bot-.4,0]),Line([vx3,bot-.4,0],[left,bot-.4,0]),Line([left,bot-.4,0],[left,bot,0])).set_color(BLUE_B)
            nodes=VGroup(Dot([left,top,0],radius=.07),Dot([left,bot,0],radius=.07))
            region=Polygon([left,top,0],[right,top,0],[right,bot,0],[left,bot,0],color=BLUE_B,fill_opacity=.15,stroke_opacity=0)
            strength=ValueTracker(.035)
            dots=always_redraw(lambda:VGroup(*[Dot([x,y,0],radius=strength.get_value(),color=BLUE_B)
                for x in np.linspace(left+.35,right-.35,5) for y in np.linspace(bot+.3,top-.3,4)]))
            arrows=VGroup(Arrow([vx2,-.55,0],[vx2,.55,0],buff=0,color=YELLOW),
                          Arrow([vx3,.55,0],[vx3,-.55,0],buff=0,color=BLUE_B))
            labels=VGroup(MathTex(r'V_2',font_size=27,color=YELLOW).next_to(arrows[0],LEFT),
                          MathTex(r'V_3',font_size=27,color=BLUE_B).next_to(arrows[1],RIGHT))
            explanation=VGroup(txt('黄色、蓝色路径组成顺时针环路 C',21),
                               txt('环路法向指向画面里；外向磁通增加',21),
                               txt('因此有向磁通 ΨC 减小',21)).arrange(DOWN,aligned_edge=LEFT,buff=.18).move_to([3.55,1.1,0])
            eq1=MathTex(r'\oint_C\mathbf E\cdot d\mathbf l=V_2+V_3',font_size=29).move_to([3.55,-.2,0])
            eq2=MathTex(r'=-\frac{d\Psi_C}{dt}=7.5+2.5=10\,\mathrm V',font_size=27).move_to([3.55,-1.,0])
            note=txt('箭头是积分方向；V₂、V₃ 采用图中表头正负极性',20).to_edge(DOWN,buff=.25)
            scene_items=[h,wires,v2,v3,nodes,region,dots,arrows,labels,explanation,eq1,eq2,note]
            self.play(FadeIn(h),Create(wires),FadeIn(nodes),FadeIn(dots),FadeIn(note))
            self.play(Create(v2),GrowArrow(arrows[0]),FadeIn(labels[0]))
            self.play(Create(v3),GrowArrow(arrows[1]),FadeIn(labels[1]),FadeIn(region))
            self.play(FadeIn(explanation),Write(eq1));self.play(strength.animate.set_value(.08),Write(eq2),run_time=4)
            self.wait(7);self.play(*[FadeOut(m) for m in scene_items])
        slide('例 1.1.5：从感应电动势求电流', ['R₁ 和 R₂ 串联；磁通增加所产生的感应电流阻碍磁通增加。', '理想电压表不取电流；电流方向由楞次定律确定。'], [r'R_1=2.5\,\Omega,\quad R_2=7.5\,\Omega,\quad I=\frac{|F_{em}|}{R_1+R_2}',r'|F_{em}|=10\,\mathrm V:\quad I=1\,\mathrm A,\quad IR_1=2.5\,\mathrm V,\quad IR_2=7.5\,\mathrm V',r'|F_{em}|=20\,\mathrm V:\quad I=2\,\mathrm A,\quad IR_1=5\,\mathrm V,\quad IR_2=15\,\mathrm V'])
        circuit_figure(10)
        slide('例 1.1.5：电压表引线的路径', ['V₁ 和 V₃ 的引线路径与 R₁ 所围区域不含变化磁通。', 'V₂ 的引线路径与 R₂ 所围区域不含变化磁通。', 'V₂ 与 V₃ 虽接在同一对节点，其引线围成的面积包含变化磁通。'], [r'V_1=IR_1=2.5\,\mathrm V,\qquad V_2=IR_2=7.5\,\mathrm V,\qquad V_3=2.5\,\mathrm V',r'\oint_C\mathbf E\cdot d\mathbf l=-d\Psi/dt\ne0'])
        slide('例 1.1.5：沿不同路径的积分', ['按图中的正负极性记录电压表读数；两条引线共同围住变化磁通。', '法拉第定律给出环路积分；这里感应电动势的大小为 10 V。', '因此不能只由两个连接节点判定读数；还必须给出引线路径。'], [r'V_1=V_3=IR_1=2.5\,\mathrm V',r'V_2=IR_2=7.5\,\mathrm V,\qquad V_2+V_3=10\,\mathrm V',r'\left|\oint_C\mathbf E\cdot d\mathbf l\right|=\left|\frac{d\Psi}{dt}\right|=10\,\mathrm V'])
        meter_path_flux()
        slide('例 1.1.5：两匝回路', ['每匝的外向磁通每秒增大 10 Wb；两匝串联，交叉处跨线。', '电流依次流过内外两匝，在图中均为顺时针。', '沿支路与相邻电阻围成的小回路无变化磁通，V₁、V₂ 等于相应电阻上的电压。'], [r'|F_{em}|=2\times10\,\mathrm V=20\,\mathrm V,\qquad I=\frac{20}{2.5+7.5}\,\mathrm A=2\,\mathrm A',r'V_1=IR_1=5\,\mathrm V,\qquad V_2=IR_2=15\,\mathrm V'])
        slide('图 1.1-16  按引线路径计算有向读数', [
            '取顺时针方向，每顺绕变化磁通区域一次，环流增加 10 V。V₂ 与 V₃ 的引线合成一匝。',
            '从右下到左下沿理想导线穿过内匝，电阻压降为零。从左下沿表支路返回右下。',
            '经 V₄ 从负端走到正端，回路共绕一匝；经 V₅ 从正端走到负端，回路共绕两匝。'
        ], [r'V_2+V_3=10\,\mathrm V\quad\Rightarrow\quad V_3=-5\,\mathrm V',
            r'-V_4=10\,\mathrm V\quad\Rightarrow\quad V_4=-10\,\mathrm V',
            r'V_5=20\,\mathrm V\qquad (|V_3|,|V_4|,|V_5|)=(5,10,20)\,\mathrm V'])
        circuit_figure(20)
        boundary_strip(self)
        slide('例 1.1.6  环路积分的长边与短边', [
            '取长边的单位方向 t̂，上长边沿 +t̂，下长边沿 −t̂。n̂ 由区域 2 指向区域 1。',
            'δ 为两长边的间距，Δl 是微小长边的长度；场有界，短边的线积分随 δ 消失。',
            'ΔF 为 F 在界面两侧的差，F 可取 E 或 H。长边很短时用界面局部场值。'
        ], [r'\oint_C\mathbf F\cdot d\mathbf l\ \xrightarrow{\delta\to0}\ \int_{\text{long edge}}(\mathbf F_1-\mathbf F_2)\cdot\hat{\mathbf t}\,dl',
            r'\oint_C\mathbf F\cdot d\mathbf l\simeq\hat{\mathbf t}\cdot\Delta\mathbf F\,\Delta l,\qquad\Delta S=\delta\Delta l'])
        slide('例 1.1.6  面积分的极限与任意切向分量', [
            '条带法向 ŝ = t̂ × n̂。磁通变化和位移电流积分随条带面积趋零。',
            '把体电流密度 J 跨厚度积分可留下表面电流密度 Jₛ，单位 A/m。',
            '两边除以 Δl，再让长边沿界面任意取向，两个切向叉积条件随之成立。'
        ], [r'\hat{\mathbf t}\cdot\Delta\mathbf E=0,\qquad\hat{\mathbf t}\cdot\Delta\mathbf H=\hat{\mathbf s}\cdot\mathbf J_s',
            r'\hat{\mathbf t}\cdot\Delta\mathbf F=\hat{\mathbf s}\cdot(\hat{\mathbf n}\times\Delta\mathbf F)',
            r'\hat{\mathbf n}\times(\mathbf E_1-\mathbf E_2)=0\quad(1.1.53),\qquad\hat{\mathbf n}\times(\mathbf H_1-\mathbf H_2)=\mathbf J_s\quad(1.1.49)'])
        slide('常用矢量恒等式', ['在直角坐标中逐分量展开，并交换连续二阶混合偏导数。', '这些恒等式用于波动方程与电磁能量关系的推导。'], [r'\nabla\times(\nabla\times\mathbf E)=\nabla(\nabla\cdot\mathbf E)-\nabla^2\mathbf E\quad(1.1.61)',r'\nabla\cdot(\mathbf E\times\mathbf H)=\mathbf H\cdot(\nabla\times\mathbf E)-\mathbf E\cdot(\nabla\times\mathbf H)\quad(1.1.62)',r'\nabla\cdot(\nabla\times\mathbf A)=0\quad(1.1.63),\qquad\nabla\times(\nabla\Phi)=0\quad(1.1.64)'])
        slide('叉积散度恒等式的分量推导', ['Eᵢ、Hₖ 是直角坐标分量；重复指标从 1 到 3 求和。', '先对乘积求导，再利用 εᵢⱼₖ 的循环置换与反对称性。'], [r'\nabla\cdot(\mathbf E\times\mathbf H)=\partial_i(\epsilon_{ijk}E_jH_k)',r'=\epsilon_{ijk}H_k\partial_iE_j+\epsilon_{ijk}E_j\partial_iH_k',r'=\mathbf H\cdot(\nabla\times\mathbf E)-\mathbf E\cdot(\nabla\times\mathbf H)\quad(1.1.62)'])
        slide('双重旋度恒等式的 x 分量', [
            '先展开外层与内层旋度。交换连续的混合偏导，再加上并减去 ∂²Eₓ/∂x²。',
            '∇² 是拉普拉斯算符，作用在 Eₓ 时为三个方向二阶偏导之和。'
        ], [r'[\nabla\times(\nabla\times\mathbf E)]_x=\partial_y(\partial_xE_y-\partial_yE_x)-\partial_z(\partial_zE_x-\partial_xE_z)',
            r'=\partial_x\partial_yE_y+\partial_x\partial_zE_z-\partial_y^2E_x-\partial_z^2E_x+\underbrace{\partial_x^2E_x-\partial_x^2E_x}_{0}',
            r'=\partial_x(\partial_xE_x+\partial_yE_y+\partial_zE_z)-(\partial_x^2+\partial_y^2+\partial_z^2)E_x',
            r'=\partial_x(\nabla\cdot\mathbf E)-\nabla^2E_x'])
        slide('双重旋度恒等式：y 分量', ['先展开两个旋度，再利用连续混合偏导可交换次序。', '加上并减去 ∂²Eᵧ/∂y²，即可整理出散度与拉普拉斯算符。'], [r'[\nabla\times(\nabla\times\mathbf E)]_y=\partial_z(\partial_yE_z-\partial_zE_y)-\partial_x(\partial_xE_y-\partial_yE_x)',r'=\partial_y(\partial_xE_x+\partial_yE_y+\partial_zE_z)-(\partial_x^2+\partial_y^2+\partial_z^2)E_y',r'=\partial_y(\nabla\cdot\mathbf E)-\nabla^2E_y'])
        slide('双重旋度恒等式：z 分量', ['对 z 分量作相同展开，再加上并减去 ∂²E_z/∂z²。', '三个分量合并得到矢量恒等式（1.1.61）。'], [r'[\nabla\times(\nabla\times\mathbf E)]_z=\partial_x(\partial_zE_x-\partial_xE_z)-\partial_y(\partial_yE_z-\partial_zE_y)',r'=\partial_z(\partial_xE_x+\partial_yE_y+\partial_zE_z)-(\partial_x^2+\partial_y^2+\partial_z^2)E_z',r'\nabla\times(\nabla\times\mathbf E)=\nabla(\nabla\cdot\mathbf E)-\nabla^2\mathbf E\quad(1.1.61)'])
        slide('叉积散度：按直角坐标展开', ['Eₓ、Eᵧ、E_z 与 Hₓ、Hᵧ、H_z 是电场和磁场的直角坐标分量。', '对三个括号分别使用乘积求导法则，再按 E 和 H 分组。'], [r'\nabla\cdot(\mathbf E\times\mathbf H)=\partial_x(E_yH_z-E_zH_y)+\partial_y(E_zH_x-E_xH_z)+\partial_z(E_xH_y-E_yH_x)',r'=H_x(\partial_yE_z-\partial_zE_y)+H_y(\partial_zE_x-\partial_xE_z)+H_z(\partial_xE_y-\partial_yE_x)',r'\quad-E_x(\partial_yH_z-\partial_zH_y)-E_y(\partial_zH_x-\partial_xH_z)-E_z(\partial_xH_y-\partial_yH_x)',r'=\mathbf H\cdot(\nabla\times\mathbf E)-\mathbf E\cdot(\nabla\times\mathbf H)\quad(1.1.62)'])
        slide('梯度的旋度与旋度的散度', ['假定场量具有连续的二阶偏导数。', '展开后，每一对混合偏导相等、符号相反，因此抵消。'], [r'[\nabla\times(\nabla\Phi)]_x=\partial_y\partial_z\Phi-\partial_z\partial_y\Phi=0',r'\nabla\cdot(\nabla\times\mathbf A)=\partial_x(\partial_yA_z-\partial_zA_y)+\partial_y(\partial_zA_x-\partial_xA_z)+\partial_z(\partial_xA_y-\partial_yA_x)=0'])
        slide('旋度的散度：逐项抵消', ['Aₓ、Aᵧ、A_z 是矢量场 A 的直角坐标分量。', '连续二阶偏导可交换次序；每一对混合偏导的符号相反。'], [r'\nabla\cdot(\nabla\times\mathbf A)=\partial_x\partial_y A_z-\partial_x\partial_z A_y+\partial_y\partial_z A_x-\partial_y\partial_x A_z+\partial_z\partial_x A_y-\partial_z\partial_y A_x',r'= (\partial_x\partial_y-\partial_y\partial_x)A_z+(\partial_y\partial_z-\partial_z\partial_y)A_x+(\partial_z\partial_x-\partial_x\partial_z)A_y=0\quad(1.1.63)'])
        slide('梯度的旋度：三个分量', ['Φ 是具有连续二阶偏导的标量函数。', '每个分量都是同一混合偏导按两种次序相减。'], [r'[\nabla\times(\nabla\Phi)]_x=(\partial_y\partial_z-\partial_z\partial_y)\Phi=0',r'[\nabla\times(\nabla\Phi)]_y=(\partial_z\partial_x-\partial_x\partial_z)\Phi=0',r'[\nabla\times(\nabla\Phi)]_z=(\partial_x\partial_y-\partial_y\partial_x)\Phi=0',r'\nabla\times(\nabla\Phi)=0\quad(1.1.64)'])
        identities_field(self)
        slide('例 1.1.7：泊松方程和拉普拉斯方程', ['静电场可由电位表示；代入电场的高斯定律。', 'ρ 是体电荷密度；无电荷区域满足拉普拉斯方程。'], [r'\mathbf E=-\nabla\Phi\quad(1.1.65)',r'\nabla^2\Phi=-\rho/\epsilon_0\quad(1.1.66)',r'\nabla^2\Phi=0\quad(1.1.67)'])
        slide('泊松方程的逐步推导', ['静电条件：磁感应强度不随时间变化，因而电场的旋度为零。', '在可用单值电位表示的区域，电场等于电位梯度的负值。', 'ε₀ 是自由空间介电常数；ρ 是体电荷密度。'], [r'\partial\mathbf B/\partial t=0\quad\Rightarrow\quad\nabla\times\mathbf E=0,\qquad\mathbf E=-\nabla\Phi\quad(1.1.65)',r'\nabla\cdot\mathbf E=\rho/\epsilon_0\quad\Rightarrow\quad-\nabla\cdot(\nabla\Phi)=\rho/\epsilon_0',r'\nabla^2\Phi=-\rho/\epsilon_0\quad(1.1.66),\qquad\rho=0\quad\Rightarrow\quad\nabla^2\Phi=0\quad(1.1.67)'])
        slide('例 1.1.8：静电位的三个方向导数', ['C 是常数；r 是从原点到观察点的距离。', '分别固定另外两个坐标求偏导，负梯度给出电场的三个分量。', 'r̂ 是从原点沿 r 方向的单位矢量；电场大小与距离平方成反比。'], [r'r=\sqrt{x^2+y^2+z^2},\qquad\Phi=C/r',r'E_x=\frac{Cx}{r^3},\qquad E_y=\frac{Cy}{r^3},\qquad E_z=\frac{Cz}{r^3}',r'\mathbf E=\frac{C(x\hat{\mathbf x}+y\hat{\mathbf y}+z\hat{\mathbf z})}{r^3}=\hat{\mathbf r}\frac{C}{r^2}'])
        slide('例 1.1.8  用链式法则求负梯度', [
            '固定另外两个坐标，分别对 x、y、z 求偏导。从 r² 的导数先得到 r 的导数。',
            '把各方向的 r 导数乘以 −dΦ/dr，就得到对应的电场分量。'
        ], [r'2r\,\partial_xr=2x,\qquad 2r\,\partial_yr=2y,\qquad 2r\,\partial_zr=2z',
            r'\frac{d\Phi}{dr}=-\frac{C}{r^2},\qquad(E_x,E_y,E_z)=-\frac{d\Phi}{dr}\left(\frac{x}{r},\frac{y}{r},\frac{z}{r}\right)',
            r'\mathbf E=\frac{C}{r^2}\,\frac{x\hat{\mathbf x}+y\hat{\mathbf y}+z\hat{\mathbf z}}{r}=\frac{C}{r^2}\hat{\mathbf r}'])
        slide('点电荷电位的梯度', ['r 是到原点的距离，r̂ 是沿径向向外的单位矢量。', '对 C/r 求梯度，电场沿径向按距离的平方衰减。'], [r'\Phi=\frac Cr,\qquad\mathbf E=-\nabla\Phi=\hat{\mathbf r}\frac C{r^2}'])
        radial_potential(self)
        slide('指标记号', ['重复的指标从 1 到 3 求和；δᵢⱼ 是克罗内克符号。', 'εᵢⱼₖ 是列维-奇维塔符号，可将叉积写成分量形式。'], [r'\mathbf A\cdot\mathbf B=A_iB_i,\quad(\mathbf A\times\mathbf B)_i=\epsilon_{ijk}A_jB_k',r'\epsilon_{ijk}\epsilon_{klm}=\delta_{il}\delta_{jm}-\delta_{im}\delta_{jl}'])
        slide('指标符号的定义', ['δᵢⱼ 在 i 与 j 相等时为 1，其余为 0。', 'εᵢⱼₖ 的三个指标有重复时为 0；123 的偶置换为 +1，奇置换为 −1。'], [r'\delta_{ij}=\begin{cases}1&i=j\\0&i\ne j\end{cases}',r'\epsilon_{123}=\epsilon_{231}=\epsilon_{312}=1,\quad\epsilon_{132}=\epsilon_{321}=\epsilon_{213}=-1',r'A_iB_i=A_1B_1+A_2B_2+A_3B_3,\qquad(\mathbf A\times\mathbf B)_1=A_2B_3-A_3B_2'])
        slide('用重复指标表示双重旋度', [
            '∂ᵢ 表示对第 i 个直角坐标求偏导。这里 i 为自由指标，其余重复指标从 1 到 3 求和。',
            '先收缩两个 ε，再用 δ 将对应指标取成相同，最后交换连续的混合偏导。'
        ], [r'[\nabla\times(\nabla\times\mathbf E)]_i=\epsilon_{ijk}\epsilon_{klm}\partial_j\partial_l E_m',
            r'=(\delta_{il}\delta_{jm}-\delta_{im}\delta_{jl})\partial_j\partial_l E_m',
            r'=\partial_j\partial_i E_j-\partial_j\partial_j E_i=\partial_i(\partial_jE_j)-\nabla^2E_i\quad(1.1.61)'])
        slide('用重复指标表示乘积散度与相消', [
            '第一式用乘积求导，并利用 ε 换两指标时变号。',
            '后两式的二阶偏导对称，而 ε 对同一对指标反对称，求和为零。'
        ], [r'\partial_i(\epsilon_{ijk}E_jH_k)=H_k\epsilon_{kij}\partial_iE_j-E_j\epsilon_{jik}\partial_iH_k\quad(1.1.62)',
            r'\partial_i(\epsilon_{ijk}\partial_jA_k)=-\epsilon_{ijk}\partial_i\partial_jA_k=0\quad(1.1.63)',
            r'\epsilon_{ijk}\partial_j\partial_k\Phi=-\epsilon_{ijk}\partial_j\partial_k\Phi=0\quad(1.1.64)'])
        slide('柱坐标微元', ['ρ 为到 z 轴的距离，φ 为方位角，z 为轴向坐标。', '线元各方向长度分别为 dρ、ρdφ、dz。'], [r'd\mathbf l=\hat{\boldsymbol\rho}\,d\rho+\hat{\boldsymbol\phi}\,\rho\,d\phi+\hat{\mathbf z}\,dz',r'dV=\rho\,d\rho\,d\phi\,dz'])
        slide('柱坐标的有向面积微元', ['每个面积分量等于另外两个方向的边长之积。', '例如法向为 ρ̂ 的面，边长为 ρ dφ 和 dz。'], [r'd\mathbf S=\hat{\boldsymbol\rho}\,\rho\,d\phi\,dz+\hat{\boldsymbol\phi}\,d\rho\,dz+\hat{\mathbf z}\,\rho\,d\rho\,d\phi'])
        def curvilinear_figure(spherical=False):
            h=txt('图 1.1-19：球坐标系与微元' if spherical else '图 1.1-18：柱坐标系与微元',30,BLUE_B).to_edge(UP)
            o=LEFT*2.3+DOWN*1.5
            ex=np.array([-0.8,-0.48,0]); ey=np.array([1.0,0,0]); ez=np.array([0,1,0])
            axes=VGroup(*[Arrow(o,o+v,buff=0,color=GREY_B) for v in [2*ex,3*ey,3.5*ez]])
            labs=VGroup(MathTex('x').next_to(axes[0].get_end(),LEFT),MathTex('y').next_to(axes[1].get_end(),RIGHT),MathTex('z').next_to(axes[2].get_end(),UP))
            phi=ValueTracker(.2); radius=2.; height=2.
            base=lambda: o+radius*(np.cos(phi.get_value())*ex+np.sin(phi.get_value())*ey)
            point=lambda: base()+height*ez
            radial=always_redraw(lambda:Line(o,base(),color=BLUE_B)); vertical=always_redraw(lambda:DashedLine(base(),point(),color=GREY_B)); dot=always_redraw(lambda:Dot(point(),color=YELLOW))
            ray=always_redraw(lambda:Arrow(o,point(),buff=0,color=YELLOW))
            note=txt('r：到原点的距离；θ：与 z 轴夹角；φ：绕 z 轴的方位角' if spherical else 'ρ：到 z 轴的距离；φ：方位角；z：高度',23).to_edge(DOWN)
            rlabel=always_redraw(lambda: MathTex(r'r' if spherical else r'\rho',font_size=27,color=YELLOW if spherical else BLUE_B).move_to((o+(point() if spherical else base()))/2+LEFT*.2+UP*.13))
            self.play(FadeIn(h),Create(axes),FadeIn(labs),FadeIn(note),Create(radial),Create(vertical),FadeIn(dot),FadeIn(rlabel))
            if spherical:self.play(GrowArrow(ray))
            self.play(phi.animate.set_value(1.1),run_time=4,rate_func=linear)
            # Project an actual small coordinate cell: angular edges are curved.
            p0=phi.get_value(); delta=.24
            if spherical:
                r0=np.sqrt(radius**2+height**2); t0=np.arctan2(radius,height)
                def proj(r,theta,azimuth):
                    return o+r*np.sin(theta)*(np.cos(azimuth)*ex+np.sin(azimuth)*ey)+r*np.cos(theta)*ez
                coord=lambda u,v,w:proj(r0+.38*u,t0+delta*v,p0+delta*w)
                names=[r'dr',r'r\,d\theta',r'r\sin\theta\,d\phi']
            else:
                coord=lambda u,v,w:o+(radius+.38*u)*(np.cos(p0+delta*v)*ex+np.sin(p0+delta*v)*ey)+(height+.4*w)*ez
                names=[r'd\rho',r'\rho\,d\phi',r'dz']
            edges=VGroup()
            for axis in range(3):
                other=[j for j in range(3) if j!=axis]
                for v in (0,1):
                    for w in (0,1):
                        def path(t,axis=axis,other=other,v=v,w=w):
                            values=[0.,0.,0.]; values[axis]=t; values[other[0]]=v; values[other[1]]=w
                            return coord(*values)
                        edges.add(ParametricFunction(path,t_range=[0,1],color=GREEN_B,stroke_width=3))
            edge_labels=VGroup(*[MathTex(v,font_size=24,color=GREEN_B) for v in names]).arrange(DOWN,aligned_edge=LEFT,buff=.15).shift(RIGHT*3.5+UP*.2)
            # 每条引线指向相应坐标方向的边，避免将三个长度误认为同一条边。
            edge_points=[coord(.5,0,0),coord(0,.5,0),coord(0,0,.5)]
            leaders=VGroup(*[Line(edge_labels[i].get_left()+LEFT*.08,edge_points[i],color=GREEN_B,stroke_width=1.5) for i in range(3)])
            azimuth_arc=ParametricFunction(lambda a:o+.7*(np.cos(a)*ex+np.sin(a)*ey),t_range=[0,p0],color=BLUE_B,stroke_width=3)
            angle_label=MathTex(r'\phi',font_size=26,color=BLUE_B).next_to(azimuth_arc,DOWN,buff=.05)
            angular_step=ParametricFunction(lambda a:o+1.3*(np.cos(a)*ex+np.sin(a)*ey),t_range=[p0,p0+delta],color=GREEN_B,stroke_width=4)
            dphi=MathTex(r'd\phi',font_size=24,color=GREEN_B).next_to(angular_step,DOWN,buff=.05)
            angle_objects=[azimuth_arc,angle_label,angular_step,dphi]
            if spherical:
                polar_arc=ParametricFunction(lambda a:o+.75*(np.cos(a)*ez+np.sin(a)*(np.cos(p0)*ex+np.sin(p0)*ey)),t_range=[0,t0],color=YELLOW,stroke_width=3)
                theta_label=MathTex(r'\theta',font_size=26,color=YELLOW).next_to(polar_arc,RIGHT,buff=.05)
                angle_objects.extend([polar_arc,theta_label])
            self.play(Create(edges),FadeIn(edge_labels),Create(leaders),*[FadeIn(m) for m in angle_objects]); self.wait(5); self.play(*[FadeOut(m) for m in list(self.mobjects)])
        curvilinear_figure(False)
        coordinate_elements(self)
        slide('球坐标微元', ['r 为半径，θ 为极角，φ 为方位角。', '三个互相垂直方向的线元长度分别为 dr、r dθ、r sinθ dφ。'], [r'd\mathbf l=\hat{\mathbf r}\,dr+\hat{\boldsymbol\theta}\,r\,d\theta+\hat{\boldsymbol\phi}\,r\sin\theta\,d\phi',r'dV=r^2\sin\theta\,dr\,d\theta\,d\phi'])
        slide('球坐标的有向面积微元', ['在半径固定的球面上，两条边分别为 r dθ 和 r sinθ dφ。', '另外两个面积分量也由相应的两条边长相乘得到。'], [r'd\mathbf S=\hat{\mathbf r}\,r^2\sin\theta\,d\theta\,d\phi+\hat{\boldsymbol\theta}\,r\sin\theta\,dr\,d\phi+\hat{\boldsymbol\phi}\,r\,dr\,d\theta'])
        curvilinear_figure(True)
        coordinate_elements(self, spherical=True)
        slide('表 1.1-1：三种正交坐标系', ['坐标依次排列；单位矢量的顺序与各坐标对应。', 'hᵢ 将坐标变化 duᵢ 换成沿该坐标方向的实际长度。'], [r'(x,y,z):\quad (h_1,h_2,h_3)=(1,1,1),\quad dV=dx\,dy\,dz',r'(\rho,\phi,z):\quad (h_1,h_2,h_3)=(1,\rho,1),\quad dV=\rho\,d\rho\,d\phi\,dz',r'(r,\theta,\phi):\quad (h_1,h_2,h_3)=(1,r,r\sin\theta),\quad dV=r^2\sin\theta\,dr\,d\theta\,d\phi'])
        slide('表 1.1-1  坐标、单位矢量与度量系数', [
            '三列依次给出坐标、对应的正向单位矢量、各方向度量系数。',
            '柱坐标 ρ 是到 z 轴的距离；球坐标 r 是到原点的距离，θ 为极角，φ 为方位角。'
        ], [r'\begin{array}{ccc}(u_1,u_2,u_3)&(\hat{\mathbf u}_1,\hat{\mathbf u}_2,\hat{\mathbf u}_3)&(h_1,h_2,h_3)\\[4pt](x,y,z)&(\hat{\mathbf x},\hat{\mathbf y},\hat{\mathbf z})&(1,1,1)\\[4pt](\rho,\phi,z)&(\hat{\boldsymbol\rho},\hat{\boldsymbol\phi},\hat{\mathbf z})&(1,\rho,1)\\[4pt](r,\theta,\phi)&(\hat{\mathbf r},\hat{\boldsymbol\theta},\hat{\boldsymbol\phi})&(1,r,r\sin\theta)\end{array}'])
        slide('一般正交坐标系', ['u₁、u₂、u₃ 是坐标；h₁、h₂、h₃ 是度量系数。', '直角坐标的度量系数为 1、1、1；柱坐标为 1、ρ、1。', '球坐标的度量系数为 1、r、r sinθ。'], [r'd\mathbf l=\sum_{i=1}^{3}\hat{\mathbf u}_i h_i\,du_i,\qquad dV=h_1h_2h_3\,du_1du_2du_3',r'\nabla\Phi=\sum_{i=1}^{3}\hat{\mathbf u}_i\frac1{h_i}\frac{\partial\Phi}{\partial u_i}'])
        slide('正交坐标梯度的推导', ['uᵢ 是坐标，hᵢ duᵢ 是相应方向的实际位移。', 'Φ 是标量函数；沿每个方向比较全微分的系数。'], [r'd\Phi=\sum_{i=1}^{3}\frac{\partial\Phi}{\partial u_i}du_i',r'd\mathbf l=\sum_{i=1}^{3}\hat{\mathbf u}_i h_i\,du_i,\qquad d\Phi=\nabla\Phi\cdot d\mathbf l',r'(\nabla\Phi)_i h_i=\frac{\partial\Phi}{\partial u_i}\quad\Rightarrow\quad\nabla\Phi=\sum_{i=1}^{3}\hat{\mathbf u}_i\frac1{h_i}\frac{\partial\Phi}{\partial u_i}'])
        slide('正交坐标系中的散度', ['D₁、D₂、D₃ 是 D 沿三个单位矢量的物理分量。', '把三个相反面上的通量差相加，再除以微元体积。'], [r'\nabla\cdot\mathbf D=\frac{1}{h_1h_2h_3}\left[\frac{\partial(h_2h_3D_1)}{\partial u_1}+\frac{\partial(h_3h_1D_2)}{\partial u_2}+\frac{\partial(h_1h_2D_3)}{\partial u_3}\right]'])
        slide('正交坐标散度的通量推导', ['相对的两个 u₁ 面面积约为 h₂h₃ du₂du₃。', 'ΔΦ₁ 是两 u₁ 面的净通量；ΔV 是微元体积。', '各面向外通量相加，再除以微小体积并取极限。'], [r'\Delta\Phi_1\simeq\frac{\partial(h_2h_3D_1)}{\partial u_1}du_1du_2du_3',r'\Delta V\simeq h_1h_2h_3\,du_1du_2du_3',r'\nabla\cdot\mathbf D=\frac{\partial_{u_1}(h_2h_3D_1)+\partial_{u_2}(h_3h_1D_2)+\partial_{u_3}(h_1h_2D_3)}{h_1h_2h_3}'])
        slide('正交坐标系中的旋度', ['行列式的第一行给出面积方向；第二行是相应的偏导。', '第三行是乘以相应线元度量系数的磁场分量。'], [r'\nabla\times\mathbf H=\frac{1}{h_1h_2h_3}\begin{vmatrix}h_1\hat{\mathbf u}_1&h_2\hat{\mathbf u}_2&h_3\hat{\mathbf u}_3\\ \partial/\partial u_1&\partial/\partial u_2&\partial/\partial u_3\\h_1H_1&h_2H_2&h_3H_3\end{vmatrix}'])
        slide('正交坐标旋度的环流推导', ['在右手正交坐标系中，C 是法向沿 û₁ 的面元边界。', '环路方向符合右手定则；H₂、H₃ 为对应方向的场分量。', 'h₂ du₂、h₃ du₃ 为面元沿两个方向的边长。'], [r'\oint_C\mathbf H\cdot d\mathbf l\simeq\left[\frac{\partial(h_3H_3)}{\partial u_2}-\frac{\partial(h_2H_2)}{\partial u_3}\right]du_2du_3',r'(\nabla\times\mathbf H)_1=\frac{1}{h_2h_3}\left[\frac{\partial(h_3H_3)}{\partial u_2}-\frac{\partial(h_2H_2)}{\partial u_3}\right]',r'(\nabla\times\mathbf H)_2,\ (\nabla\times\mathbf H)_3:\quad 1\to2\to3\to1'])
        slide('正交坐标系中的拉普拉斯算符', ['对梯度取散度；每项先沿一个坐标方向求导。', '代入不同坐标的度量系数，就得到相应坐标中的表达式。'], [r'\nabla^2\Phi=\frac{1}{h_1h_2h_3}\sum_{i=1}^{3}\frac{\partial}{\partial u_i}\left(\frac{h_1h_2h_3}{h_i^2}\frac{\partial\Phi}{\partial u_i}\right)'])
        slide('拉普拉斯算符：由梯度代入散度', ['先求 Φ 的三个梯度分量，再把它们代入散度公式。', '∂ᵤᵢ 表示对 uᵢ 求偏导；hᵢ 允许随坐标变化。'], [r'(\nabla\Phi)_1=\frac1{h_1}\frac{\partial\Phi}{\partial u_1},\quad(\nabla\Phi)_2=\frac1{h_2}\frac{\partial\Phi}{\partial u_2},\quad(\nabla\Phi)_3=\frac1{h_3}\frac{\partial\Phi}{\partial u_3}',r'\nabla^2\Phi=\frac1{h_1h_2h_3}\left[\partial_{u_1}\!\left(\frac{h_2h_3}{h_1}\partial_{u_1}\Phi\right)+\partial_{u_2}\!\left(\frac{h_3h_1}{h_2}\partial_{u_2}\Phi\right)+\partial_{u_3}\!\left(\frac{h_1h_2}{h_3}\partial_{u_3}\Phi\right)\right]'])
        slide('例 1.1.9  由散度定理得到点电荷通量', ['电位仅随 r 变化，因此梯度只剩径向项。ε₀ 为自由空间介电常数。', 'V 包围原点，S 是它的外表面。对 D 应用散度定理，再代入高斯定律。'], [
            r'\mathbf E=-\hat{\mathbf r}\frac{\partial(C/r)}{\partial r}=\hat{\mathbf r}\frac{C}{r^2},\qquad\mathbf D=\epsilon_0\mathbf E',
            r'\iiint_V dV\,\nabla\cdot\mathbf D=\iint_S d\mathbf S\cdot\mathbf D\quad(1.1.68)',
            r'\iiint_V\rho\,dV=\iint_S d\mathbf S\cdot\mathbf D\quad(1.1.69)'])
        slide('球面通量与点电荷电场的推导', ['δ 为球半径，θ 和 φ 分别为极角和方位角。外法向与径向单位矢量相同。', '面积元含 δ²，D 的径向分量含 1/δ²；两项在相乘时抵消。', '对整球积分并令通量等于包围的电荷 q，求得 C。'], [
            r'\mathbf D|_{r=\delta}=\hat{\mathbf r}\,\frac{\epsilon_0 C}{\delta^2},\qquad d\mathbf S=\hat{\mathbf r}\,\delta^2\sin\theta\,d\theta\,d\phi',
            r'q=\iint_S\mathbf D\cdot d\mathbf S=\epsilon_0 C\int_0^{2\pi}d\phi\int_0^\pi\sin\theta\,d\theta',
            r'q=\epsilon_0 C\cdot2\pi\cdot 2=4\pi\epsilon_0 C,\qquad C=\frac{q}{4\pi\epsilon_0}'])
        slide('点电荷产生的静电场', ['r 是距点电荷的距离；r̂ 是径向向外的单位矢量。', '将 C = q/(4πε₀) 代入 E = r̂ C/r²。'], [r'\mathbf E=\hat{\mathbf r}\frac{q}{4\pi\epsilon_0r^2}\quad(1.1.70)'])
        point_charge_flux(self)
        linked_gauss(self)
        charge_animation()


