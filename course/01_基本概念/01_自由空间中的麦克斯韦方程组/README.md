# 1.1 自由空间中的麦克斯韦方程组

本目录包含 1.1 节的 Manim 源码。引言、1.1.1 空间频率 k、1.1.2 矢量分析与边界条件各有一个入口，三个入口共用 `integrated_lesson.py` 和同目录的动画模块。视频包含正文例题 1.1.1 至 1.1.9，课后习题省略。

| 视频 | Manim 入口 |
| --- | --- |
| [引言](../../../media/videos/lesson_1_1_intro/720p15/Section11Introduction.mp4) | [lesson_1_1_intro.py](lesson_1_1_intro.py) |
| [1.1.1 空间频率 k](../../../media/videos/lesson_1_1_1/720p15/Section111.mp4) | [lesson_1_1_1.py](lesson_1_1_1.py) |
| [1.1.2 矢量分析与边界条件](../../../media/videos/lesson_1_1_2/720p15/Section112.mp4) | [lesson_1_1_2.py](lesson_1_1_2.py) |
| [第 1.1 节完整视频](../../../media/videos/integrated_lesson/720p15/IntegratedLesson.mp4) | [integrated_lesson.py](integrated_lesson.py) |

[逐页核验表](逐页核验.md) 列出印刷页、公式、例题、动画演示和分段视频时码。

在仓库根目录安装 Manim、LaTeX、FFmpeg 及 Microsoft YaHei 字体后，分别运行：

```powershell
python -m manim -qm --fps 15 'course/01_基本概念/01_自由空间中的麦克斯韦方程组/lesson_1_1_intro.py' Section11Introduction
python -m manim -qm --fps 15 'course/01_基本概念/01_自由空间中的麦克斯韦方程组/lesson_1_1_1.py' Section111
python -m manim -qm --fps 15 'course/01_基本概念/01_自由空间中的麦克斯韦方程组/lesson_1_1_2.py' Section112
```

完整连续场景可运行 `python -m manim -qm --fps 15 'course/01_基本概念/01_自由空间中的麦克斯韦方程组/integrated_lesson.py' IntegratedLesson`。复现发布版的分节首屏时，依次拼接三个独立视频。并行渲染时，为每个进程设置各自的 `--media_dir`。首次编译 LaTeX 公式可能需要较长时间，1.1.2 入口会先跳过前面两段的动画。

（1.1.24）保留编号，通过量纲和相速关系补齐印刷式漏排的等号。（1.1.57）和（1.1.59）展示含 `∇×B` 的原印式，并给出法拉第定律与磁通定义中的 `B` 形式。图 1.1-16 保留原图表头极性，标明按该极性得到的有向读数及其大小。
