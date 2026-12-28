# 脑电仿真

[文档目录](../../../README.md#文档目录) · [English](../../en/simulation/README.md)

[EEG Simulator](https://github.com/EEG-DB/eeg-simulator/blob/main/README_zh.md) 使用 MNE-Python 和 PyQt6，将耦合皮层源通过正向模型投影到头皮电极。可设置噪声、伪迹和时长，查看波形、FFT 与地形图。

1. 第一次只启用一个源，保存模型、频率、布局、采样率和时长。第二次只改变源频率。
2. 分别导出 EDF 或 FIF，按[首次导入](../tutorials/first-recording.md)写入两个 Study。LSL 是模拟器的另一种输出。
3. 核对通道顺序、覆盖和时长。在相同导联和窗口下比较频谱峰值与设定频率。若位置不符，先核对采样率和显示滤波。

```mermaid
flowchart TD
    A["Anatomical Model"]
    B["Cortical Signal Sources"]
    C["Source Coupling"]
    D["Forward Model"]
    E["Electrode Montage"]
    F["Noise and Artifacts"]
    G["Simulated EEG"]
    H["Real-time Visualization"]
    I["EDF / FIF / LSL"]

    A --> D
    B --> C
    C --> D
    E --> D
    D --> G
    F --> G
    G --> H
    G --> I

    classDef default fill:#F2ECFA,stroke:#684E91,color:#281D39
    classDef result fill:#FFF0CF,stroke:#B36B00,color:#281D39
    class G,H,I result
```

## 解剖模型

![解剖模型](../../assets/simulation/model.png)

## 皮层信号源

![皮层信号源](../../assets/simulation/source.png)

## 实时阅览

![实时波形与频谱](../../assets/simulation/realtime.png)
