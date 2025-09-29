# 🎨 SD线稿提取器 - 5种最佳方法

一个功能强大的图案线稿提取工具，专为Stable Diffusion等AI绘画工具设计，提供5种最佳的线稿提取方法。

## ✨ 特性

- **5种最佳线稿提取方法**：ControlNet Canny、Lineart、Scribble、传统Sobel、HED深度学习
- **Web界面**：直观易用的Gradio界面
- **RESTful API**：支持单张和批量处理
- **高性能**：GPU加速，内存优化
- **易于部署**：一键安装，开箱即用

## 🚀 快速开始

### 环境要求

- Python 3.8+
- CUDA 11.8+ (推荐，用于GPU加速)
- 8GB+ RAM (推荐16GB+)

### 安装步骤

1. **克隆项目**
```bash
git clone <repository-url>
cd 部署sd5种提取图案线稿
```

2. **安装依赖**
```bash
pip install -r requirements.txt
```

3. **启动Web界面**
```bash
python lineart_extractor.py
```

4. **启动API服务器**
```bash
python api_server.py
```

## 📖 使用方法

### Web界面使用

1. 打开浏览器访问 `http://localhost:7860`
2. 上传要处理的图片
3. 选择线稿提取方法
4. 调整参数（如Canny阈值）
5. 点击"开始提取"按钮
6. 查看结果并下载

### API使用

#### 单张图片提取
```bash
curl -X POST "http://localhost:8000/extract" \
  -F "file=@your_image.jpg" \
  -F "method=ControlNet Canny" \
  -F "low_threshold=100" \
  -F "high_threshold=200"
```

#### 批量处理
```bash
curl -X POST "http://localhost:8000/batch_extract" \
  -F "files=@image1.jpg" \
  -F "files=@image2.jpg" \
  -F "method=ControlNet Lineart"
```

#### 使用所有方法
```bash
curl -X POST "http://localhost:8000/extract_all_methods" \
  -F "file=@your_image.jpg"
```

## 🔧 5种线稿提取方法详解

### 1. ControlNet Canny边缘检测
- **适用场景**：清晰的边缘线稿，建筑、机械等
- **特点**：边缘清晰，细节丰富
- **参数**：低阈值(0-255)、高阈值(0-255)

### 2. ControlNet Lineart线稿
- **适用场景**：动漫风格，人物线稿
- **特点**：线条流畅，风格统一
- **参数**：无需额外参数

### 3. ControlNet Scribble涂鸦
- **适用场景**：手绘风格，创意线稿
- **特点**：自然随意，艺术感强
- **参数**：无需额外参数

### 4. 传统Sobel边缘检测
- **适用场景**：通用边缘检测，快速处理
- **特点**：计算快速，资源占用少
- **参数**：无需额外参数

### 5. HED深度学习边缘检测
- **适用场景**：复杂图像，最佳效果
- **特点**：AI驱动，效果最佳
- **参数**：无需额外参数

## 📊 性能对比

| 方法 | 速度 | 质量 | 资源占用 | 适用场景 |
|------|------|------|----------|----------|
| ControlNet Canny | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | 清晰边缘 |
| ControlNet Lineart | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | 动漫风格 |
| ControlNet Scribble | ⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | 手绘风格 |
| 传统Sobel | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | 快速处理 |
| HED深度学习 | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐ | 最佳效果 |

## 🛠️ 高级配置

### GPU内存优化
```python
# 在lineart_extractor.py中调整
extractor = LineartExtractor(device="cuda")
```

### 批处理大小调整
```python
# 在api_server.py中调整
batch_size = 4  # 根据GPU内存调整
```

## 📁 项目结构

```
部署sd5种提取图案线稿/
├── lineart_extractor.py    # 主程序，包含5种提取方法
├── api_server.py          # FastAPI服务器
├── requirements.txt       # 依赖包列表
├── README.md             # 项目说明
└── examples/             # 示例图片（可选）
```

## 🔍 API文档

启动API服务器后，访问 `http://localhost:8000/docs` 查看完整的API文档。

### 主要端点

- `GET /` - API信息
- `GET /health` - 健康检查
- `GET /methods` - 获取所有方法
- `POST /extract` - 单张图片提取
- `POST /batch_extract` - 批量处理
- `POST /extract_all_methods` - 使用所有方法

## 🐛 故障排除

### 常见问题

1. **CUDA内存不足**
   - 减少批处理大小
   - 使用CPU模式：`device="cpu"`

2. **模型下载失败**
   - 检查网络连接
   - 使用镜像源

3. **依赖安装失败**
   - 更新pip：`pip install --upgrade pip`
   - 使用conda环境

### 日志查看

```bash
# 查看详细日志
python lineart_extractor.py --verbose
python api_server.py --log-level debug
```

## 🤝 贡献

欢迎提交Issue和Pull Request！

## 📄 许可证

MIT License

## 🙏 致谢

- [Stable Diffusion](https://github.com/Stability-AI/stablediffusion)
- [ControlNet](https://github.com/lllyasviel/ControlNet)
- [Gradio](https://github.com/gradio-app/gradio)
- [FastAPI](https://github.com/tiangolo/fastapi)

---

**享受AI绘画的乐趣！** 🎨✨
