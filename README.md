# 使用目录

该项目使用uv管理环境， 目的是快速上手使用tensorrt和onnx和tvm

## 1. 模型信息

- 模型名称：Qwen/Qwen2.5-0.5B-Instruct
- 来源：HuggingFace Hub
- 用途：
  - 本地推理
  - ONNX 导出
  - TensorRT engine 构建
  - TVM 编译

---

## 2. 模型下载方式

模型通过脚本下载：

```bash
python scripts/download_qwen.py
```

`scripts/smoke_load.py是用于检测是否加载成功的`  

```bash
uv run python scripts/smoke_load.py
```