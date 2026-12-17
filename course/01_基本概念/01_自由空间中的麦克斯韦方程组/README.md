# 1.1 自由空间中的麦克斯韦方程组

本目录包含 1.1 节的 Manim 场景：引言、1.1.1 空间频率 k、1.1.2 矢量分析与边界条件。三个入口共用 `integrated_lesson.py` 和同目录下的 `figure_*.py`、`linked_animations.py`、`spectrum_scales.py`、`coordinate_elements.py`、`point_charge_flux.py`、`potential_gradient.py`、`radial_potential.py`、`gauss_charge.py`、`identities_field.py`、`continuity_field.py`。教材习题不包含在视频内。

在仓库根目录安装 Manim、LaTeX、FFmpeg 及 Microsoft YaHei 字体后，分别运行：

```powershell
python -m manim -qm --fps 15 'course/01_基本概念/01_自由空间中的麦克斯韦方程组/lesson_1_1_intro.py' Section11Introduction
python -m manim -qm --fps 15 'course/01_基本概念/01_自由空间中的麦克斯韦方程组/lesson_1_1_1.py' Section111
python -m manim -qm --fps 15 'course/01_基本概念/01_自由空间中的麦克斯韦方程组/lesson_1_1_2.py' Section112
```

完整连续场景可运行 `python -m manim -qm --fps 15 'course/01_基本概念/01_自由空间中的麦克斯韦方程组/integrated_lesson.py' IntegratedLesson`。并行渲染时应给每个进程设置不同的 `--media_dir`，以免 Manim 共享临时文件发生冲突。各入口仍会构造其他小节的对象，因此渲染和首次编译公式可能需要较长时间。

教材中的（1.1.57）和（1.1.59）印刷式包含 `∇×B`；课程展示原印式并单独给出与法拉第定律和磁通定义相符的 `B` 形式。

仓库中的 `media/videos/integrated_lesson/720p15/IntegratedLesson.mp4` 由上述三个独立视频依次拼接，因此每个分节开始都会再次展示四个方程及其名称。
