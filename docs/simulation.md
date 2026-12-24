# 脑电仿真 / EEG Simulator

[EEG Simulator](https://github.com/EEG-DB/eeg-simulator) 使用 MNE-Python 和 PyQt6，根据皮层源、源间耦合、电极布局和正向模型生成头皮信号。可设置噪声、伪迹和时长，观察波形、FFT 和头皮地形图。

## 从一份可核对的记录开始

第一次测试可以只启用一个信号源，记下频率、电极布局、采样率和时长。第二次只改变一个参数，保留两份输出，便于区分文件转换和信号变化。

## 用模拟记录验证 Studio

1. 准备解剖模型与电极布局，选择皮层源及耦合参数。记录仿真配置，便于核对预期信号。
2. 设置固定时长并导出 EDF 或 FIF。模拟器还支持 LSL 流。这里的文件工作流使用导出文件。
3. 在 Studio 打开数据库，导入输出文件并检查通道、采样率和时长。用相同导联和窗口比较频谱，另存研究标注。
4. 对照两份记录的通道顺序和有效区间。在相同选区查看频谱，确认变化与模拟参数一致。需要多人判读时继续[团队协作](collaboration.md)。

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

### 解剖模型 / Anatomy
![Anatomy](../profile/assets/model.png)

### 皮层源 / Sources
![Sources](../profile/assets/source.png)

### 实时阅览 / Live view
![Visualization](../profile/assets/realtime.png)

## English

EEG Simulator uses MNE-Python and PyQt6 to project coupled cortical sources through a forward model onto scalp sensors. Configure the montage, noise, artifacts and duration. Inspect waveforms, FFT and topographic views.

Save the model and source parameters, export a known duration to EDF or FIF and import the file in Studio. Verify channels, sampling rates and duration. Compare spectra under matching montages and window bounds. Save research labels independently. LSL streaming is a separate simulator output.

[第一次导入 / First import](getting-started.md) · [文档中心 / Guides](../README.md)
