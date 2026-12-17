from itertools import product

from manim import *
import numpy as np


def coordinate_elements(scene, spherical=False):
    """关联图 1.1-18、19 中的坐标边长、面积元与体积元。"""
    if spherical:
        system = '球坐标'
        coordinates = (r'r', r'\theta', r'\phi')
        normals = (r'\hat{\mathbf r}', r'\hat{\boldsymbol\theta}', r'\hat{\boldsymbol\phi}')
        lengths = (r'dr', r'r\,d\theta', r'r\sin\theta\,d\phi')
        areas = (r'r^2\sin\theta\,d\theta\,d\phi', r'r\sin\theta\,dr\,d\phi', r'r\,dr\,d\theta')
        volume_tex = r'r^2\sin\theta\,dr\,d\theta\,d\phi'
    else:
        system = '柱坐标'
        coordinates = (r'\rho', r'\phi', r'z')
        normals = (r'\hat{\boldsymbol\rho}', r'\hat{\boldsymbol\phi}', r'\hat{\mathbf z}')
        lengths = (r'd\rho', r'\rho\,d\phi', r'dz')
        areas = (r'\rho\,d\phi\,dz', r'd\rho\,dz', r'\rho\,d\rho\,d\phi')
        volume_tex = r'\rho\,d\rho\,d\phi\,dz'

    title = Text(f'{system}：由线元构造面积元和体积元', font='Microsoft YaHei', font_size=30).to_edge(UP)
    note = Text('在足够小的微元内，用局部正交边长计算。', font='Microsoft YaHei', font_size=20).to_edge(DOWN)
    origin = np.array([-3.2, -.95, 0])
    spans = np.array([[2.0, -.35, 0], [-.9, .9, 0], [0, 1.5, 0]])
    colors = (YELLOW, GREEN_B, BLUE_B)

    def point(corner):
        return origin + np.asarray(corner) @ spans

    def corners(axis, level):
        return [point(np.insert(pair, axis, level)) for pair in ((0, 0), (1, 0), (1, 1), (0, 1))]

    wireframe = VGroup()
    for axis in range(3):
        for pair in product((0, 1), repeat=2):
            start = point(np.insert(pair, axis, 0))
            wireframe.add(Line(start, start + spans[axis], color=GREY_B, stroke_width=2))
    length_heading = Text('三个局部正交方向的边长', font='Microsoft YaHei', font_size=24)
    length_rows = VGroup(*[
        MathTex(normal, r':\quad', length, font_size=32, color=color)
        for normal, length, color in zip(normals, lengths, colors)
    ]).arrange(DOWN, aligned_edge=LEFT, buff=.19)
    legend = VGroup(length_heading, length_rows).arrange(DOWN, buff=.25).move_to([2.8, .85, 0])
    scene.play(FadeIn(title), Create(wireframe), FadeIn(legend), FadeIn(note))

    for axis in range(3):
        side_a, side_b = [index for index in range(3) if index != axis]
        a, b, c, d = corners(axis, 1)
        face = Polygon(a, b, c, d, color=colors[axis], stroke_width=2, fill_opacity=.33)
        sides = VGroup(
            Line(a, b, color=colors[side_a], stroke_width=5),
            Line(a, d, color=colors[side_b], stroke_width=5),
        )
        center = (a + c) / 2
        direction = spans[axis] / np.linalg.norm(spans[axis])
        arrow_length = (1, 1.65, 1)[axis]
        normal = Arrow(center, center + arrow_length * direction, buff=0, color=colors[axis], stroke_width=5)
        normal_label = MathTex(normals[axis], font_size=29, color=colors[axis]).next_to(normal.get_end(), direction, buff=.1)
        caption = VGroup(
            MathTex(coordinates[axis], font_size=28),
            Text('固定，正向法矢为', font='Microsoft YaHei', font_size=23),
            MathTex(normals[axis], font_size=28, color=colors[axis]),
        ).arrange(RIGHT, buff=.1).move_to([0, -1.87, 0])
        area = MathTex(
            rf'd\mathbf S_{{{coordinates[axis]}}}={normals[axis]}',
            rf'\,({lengths[side_a]})', rf'({lengths[side_b]})',
            rf'={normals[axis]}\,{areas[axis]}', font_size=34,
        ).move_to([0, -2.55, 0])
        area[1].set_color(colors[side_a])
        area[2].set_color(colors[side_b])
        scene.play(FadeIn(face), Create(sides), GrowArrow(normal), FadeIn(normal_label), Write(caption))
        scene.play(Indicate(length_rows[side_a]), Indicate(length_rows[side_b]), Write(area), run_time=2)
        scene.wait(5)
        scene.play(*[FadeOut(mob) for mob in (face, sides, normal, normal_label, caption, area)])

    volume_faces = VGroup(*[
        Polygon(*corners(axis, 1), color=colors[axis], stroke_width=2, fill_opacity=.23)
        for axis in range(3)
    ])
    volume_caption = Text('三条边长相乘得到体积元', font='Microsoft YaHei', font_size=23).move_to([0, -1.87, 0])
    volume = MathTex(
        r'dV=', *(rf'({length})' for length in lengths), '=' + volume_tex, font_size=34,
    ).move_to([0, -2.55, 0])
    for factor, color in zip(volume[1:4], colors):
        factor.set_color(color)
    scene.play(FadeIn(volume_faces), FadeIn(volume_caption), Write(volume))
    scene.wait(6)
    scene.play(*[FadeOut(mob) for mob in list(scene.mobjects)])


class CoordinateElements(Scene):
    def construct(self):
        self.camera.background_color = '#101827'
        coordinate_elements(self)
        coordinate_elements(self, spherical=True)
