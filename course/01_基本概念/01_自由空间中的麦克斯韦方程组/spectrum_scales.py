from manim import *
import numpy as np


def spectrum_scales(scene):
    """图 1.1-5：四条对数尺度通过同一频率游标联动。"""
    def text(s,size=23,color=WHITE): return Text(s,font='Microsoft YaHei',font_size=size,color=color)
    title=text('图 1.1-5：电磁波谱与四种尺度',30,BLUE_B).to_edge(UP)
    bottom=-2.35; top=2.0
    def yy(logf): return bottom+(logf/22)*(top-bottom)
    xs=[-5.0,-2.1,1.15,4.45]
    headings=[r'k/K_0',r'\lambda\ (\mathrm m)',r'\hbar\omega\ (\mathrm{eV})',r'f\ (\mathrm{Hz})']
    scales=VGroup(*[Line([x,bottom,0],[x,top,0],color=GREY_B) for x in xs])
    header=VGroup(*[MathTex(s,font_size=24).move_to([x,2.35,0]) for x,s in zip(xs,headings)])
    # 同一水平线对应相同频率；四个数值由自由空间关系换算。
    ticks=VGroup(); labels=VGroup()
    for e in [0,4,8,12,16,20]:
        for j,x in enumerate(xs):
            ticks.add(Line([x-.08,yy(e),0],[x+.08,yy(e),0],color=GREY_B))
        def sci(value):
            power=int(np.floor(np.log10(value)))
            mantissa=value/10**power
            return fr'{mantissa:.1f}\!\times\!10^{{{power}}}'
        values=[10.0**e/3e8,3e8/10.0**e,4.135667696e-15*10.0**e,10.0**e]
        for x,value in zip(xs,values):
            labels.add(MathTex(sci(value),font_size=15).next_to([x,yy(e),0],LEFT,buff=.12))
    bands=[('无线电 / 微波',9,BLUE_B),('红外',13,RED_B),('可见光',14.7,YELLOW),('紫外',16,PURPLE_B),('X 射线',18,PINK),('γ 射线',21,WHITE)]
    names=VGroup(*[text(n,18,c).move_to([2.65,yy(e),0]) for n,e,c in bands])
    marker=ValueTracker(9)
    guide=always_redraw(lambda:Line([xs[0],yy(marker.get_value()),0],[xs[-1],yy(marker.get_value()),0],color=YELLOW,stroke_width=3))
    def info():
        f=10**marker.get_value(); wavelength=3e8/f; kval=f/3e8; energy=4.135667696e-15*f
        return text(f'f={f:.2g} Hz   λ={wavelength:.2g} m   k/K₀={kval:.2g}   ℏω={energy:.2g} eV',20).to_edge(DOWN)
    readout=always_redraw(info)
    explanation=text('游标上移：频率、空间频率和光子能量增加；波长减小',20).next_to(title,DOWN,buff=.12)
    scene.play(FadeIn(title),FadeIn(explanation),Create(scales),FadeIn(header),FadeIn(ticks),FadeIn(labels),FadeIn(names),Create(guide),FadeIn(readout))
    scene.play(marker.animate.set_value(14.7),run_time=7,rate_func=linear)
    scene.wait(2)
    scene.play(marker.animate.set_value(19),run_time=5,rate_func=linear)
    scene.wait(4)
    scene.play(*[FadeOut(m) for m in list(scene.mobjects)])


class SpectrumScales(Scene):
    def construct(self):
        self.camera.background_color='#101827'
        spectrum_scales(self)

