# qr-gemini-generator — 本地确定性二维码生成器

[English](README.md) | [Español](README.es.md) | **中文**

基于 `links.json` 的本地确定性二维码生成器，提供安全的输入校验、稳定的文件名规范化以及人工在环（**HITL**）审核。

## 文档索引（按顺序阅读）
1. [说明指南](./docs/EXPLANATORY_GUIDE.md)
2. [问题与改进](./docs/ERRORS_AND_IMPROVEMENTS.md)
3. [测试与测量](./docs/TESTS_AND_MEASUREMENTS.md)

## 架构与安全
- [架构说明](ARCHITECTURE.md) — 输入校验、安全文件名规范化与与顺序无关的 SHA-256 冲突消解。
- [安全策略](SECURITY.md) — 威胁模型、防御控制与 HITL 核验流程。

## 环境要求与快速开始
- Python 3.10+ 及 `requirements.txt` 中的依赖（`pip install -r requirements.txt`）。
- 运行 `python generate_qrs.py`，并使用 `python -m unittest discover -s tests -v` 验证测试。

## 范围与 HITL
- 官方三语文档集：`README.md`（EN）、`README.es.md`（ES）与 `README.zh.md`（ZH）。
- 校验 HTTP(S) 链接，规范化安全文件名并提供回退名称，避免重名条目因顺序不同产生冲突。
- 发布或分发前，务必在 **HITL** 人工核验目标链接与生成的二维码文件。

## 作者与联系方式
**Cris Díaz**（`@Cris-Diaz-EP`）

- **Direct contact:** [azimut.protocol@proton.me](mailto:azimut.protocol@proton.me)

Copyright (c) 2026 Cris Díaz. 保留所有权利 (All rights reserved). See [LICENSE](LICENSE).