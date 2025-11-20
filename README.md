
# GJB/z 299 Reliability Calculator (简易版)

这是一个基于 Python 的失效率计算工具，参考 GJB/z 299 标准（类似于 MIL-HDBK-217）。它可以帮助你计算单个元器件或整个模块的失效率（Failure Rate）和平均无故障时间（MTBF）。

**特别说明：本软件支持“小白”使用，无需深厚的编程背景！**

---

## 1. 准备工作 (Installation)

在使用本软件之前，你需要确保电脑上安装了 **Python**。

### 第一步：安装 Python
1.  访问 Python 官网：[python.org](https://www.python.org/downloads/)。
2.  下载最新版本的 Python (例如 Python 3.10 或更高)。
3.  **重要：** 在安装界面，务必勾选 **"Add Python to PATH"** (将 Python 添加到环境变量)，然后点击 Install Now。

### 第二步：下载本软件
如果你是在 GitHub 上看到这个项目：
1.  点击页面右上角的绿色的 **Code** 按钮。
2.  选择 **Download ZIP**。
3.  下载完成后，解压缩到一个你可以找到的文件夹（例如桌面上的 `reliability_tool` 文件夹）。

---

## 2. 如何运行 (Running the Tool)

### Windows 用户
1.  打开解压后的文件夹。
2.  在文件夹空白处，按住 `Shift` 键并点击鼠标 **右键**。
3.  选择 **"在此处打开 Powershell 窗口"** 或 **"在此处打开命令提示符"**。

### Mac / Linux 用户
1.  打开终端 (Terminal)。
2.  输入 `cd` 并加上文件夹路径，例如：`cd ~/Desktop/reliability_tool`。

---

## 3. 使用指南 (User Guide)

本软件有两种主要用法：

### 用法 A：计算单个元器件 (Single Part)
如果你只想算某一个特定器件的失效率。

在命令行中输入：
```bash
python main.py --pn RC0402JR-0710KL --env GB --quality COMMERCIAL
```

*   `--pn`: 厂家型号 (Part Number)。
*   `--env`: 环境代码 (例如 `GB`=地面友好, `GF`=地面固定, `GM`=地面移动)。
*   `--quality`: 质量等级 (例如 `COMMERCIAL`=商业级, `JANTX`=军级)。

**输出示例：**
```text
Total Failure Rate (Failures/10^6h): 0.0069
MTBF (Hours):                        144794770.87
```

### 用法 B：导入 BOM 表批量计算 (BOM Import)
如果你有一个 Excel/CSV 格式的物料清单 (BOM)。

1.  **准备 CSV 文件**：
    你可以使用 Excel 编辑，然后“另存为”选择 **CSV (逗号分隔)** 格式。
    文件内容格式如下（第一行必须是标题）：

    ```csv
    RefDes,PartNumber,Environment,Quality,Temperature,Power_Operating,Voltage_Operating
    R1,RC0402JR-0710KL,GB,COMMERCIAL,25,0.01,0
    C1,CC0603KRX7R9BB104,GB,COMMERCIAL,25,0,5.0
    ```

    *   `RefDes`: 位号 (如 R1, U2)
    *   `PartNumber`: 厂家型号
    *   `Environment`: 环境 (GB, GF, GM...)
    *   `Quality`: 质量 (COMMERCIAL, JANTX...)
    *   `Temperature`: 工作温度 (摄氏度)
    *   `Power_Operating`: 工作功率 (瓦特，仅电阻需要，其他填0)
    *   `Voltage_Operating`: 工作电压 (伏特，仅电容需要，其他填0)

2.  **运行计算**：
    假设你的 CSV 文件名为 `my_bom.csv`，输入：
    ```bash
    python main.py --bom my_bom.csv
    ```

---

## 4. 高级功能：修改计算参数 (Configuration)

本软件允许你**手动维护** GJB299 的核心数据，而不需要修改代码。

1.  打开 `config` 文件夹。
2.  用记事本或代码编辑器打开 `gjb299_tables.json` 文件。
3.  你会看到类似这样的内容：

    ```json
    {
        "ENV_FACTORS": {
            "GB": 1.0,
            "GF": 2.0
            ...
        },
        "RESISTOR_FACTORS": {
            "BASE_TEMP_ACTIVATION_ENERGY": 50.0
        }
    }
    ```

4.  **如何修改：**
    *   如果你觉得 "GB" 环境的系数应该是 1.5 而不是 1.0，直接把 `1.0` 改成 `1.5`。
    *   保存文件。
    *   下次运行软件时，它会自动使用你修改后的新数值进行计算！

---

## 常见问题 (FAQ)

**Q: 运行报错 `python: command not found`?**
A: 尝试使用 `python3` 代替 `python`。如果还是不行，请重新安装 Python 并确保勾选了 "Add to PATH"。

**Q: 支持哪些元器件？**
A: 目前支持 **Resistor** (电阻), **Capacitor** (电容), **Microcircuit** (集成电路)。更多的器件需要在 `src/data/parts_db.json` 中添加定义。

**Q: 怎么添加新的元器件型号？**
A: 打开 `src/data/parts_db.json`，参照现有的格式添加你的新器件参数（如阻值、容值、门电路数量等）。
