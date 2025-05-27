# Prefect Distributed Task Scheduling Demo

这是一个使用Prefect库实现的分布式任务调度演示项目。该项目允许worker和server部署在不同的主机上，并使用uv作为包管理工具。

## 项目概述

本演示项目使用Prefect 3.x版本创建了一个分布式任务调度系统，包含以下功能：

- 分布式任务执行与调度
- 可部署在不同主机上的worker和server
- 多种任务流（flow）定义
- 命令行界面（CLI）
- 易于配置的部署选项

## 依赖要求

- Python >= 3.12.3
- uv (用于包管理)
- Prefect >= 3.4.0
- 其他依赖在pyproject.toml中定义

## 安装

推荐使用uv作为包管理工具进行安装：

```bash
# 安装uv（如果尚未安装）
pip install uv

# 使用uv安装项目
uv pip install -e .
```

## 项目结构

```
prefect_demo/
├── __init__.py     # 包初始化文件
├── cli.py          # 命令行接口
├── config.py       # 配置管理
├── flows.py        # Prefect流定义
├── tasks.py        # Prefect任务定义
└── worker.py       # Worker实现
pyproject.toml      # 项目配置和依赖
README.md           # 本文档
```

## 使用方法

由于项目是以Python模块形式安装的，因此需要使用Python模块的方式运行命令。请确保您已经激活了正确的虚拟环境。

### 激活虚拟环境

在执行任何命令前，首先需要激活由uv创建的虚拟环境：

```bash
source /path/to/your/venv/bin/activate  # 例如: source /Users/yuwenhao/Programs/demo-space/req_demo_python/.venv/bin/activate
```

### 启动Prefect服务器

要启动Prefect服务器（通常在一台专用主机上）：

```bash
prefect server start --host 0.0.0.0 --port 4200
```

这将启动Prefect API服务器，默认绑定到`0.0.0.0:4200`。

### 创建工作池和队列

创建工作池和工作队列：

```bash
# 创建工作池
prefect worker-pool create my-worker-pool --type process

# 创建工作队列
prefect work-queue create default --pool my-worker-pool
```

### 创建部署

从我们的流创建部署（首先需要在项目目录中运行）：

```bash
# 为数据处理流创建部署
prefect deployment build prefect_demo.flows:data_processing_flow --name data-processing --cron "0 * * * *" --apply

# 为批处理流创建部署
prefect deployment build prefect_demo.flows:batch_processing_flow --name batch-processing --cron "0 * * * *" --apply
```

### 启动Worker

在工作节点上启动worker（可以在与server不同的主机上）：

```bash
# 设置Prefect API URL环境变量指向服务器
export PREFECT_API_URL=http://server-hostname:4200/api

# 启动worker
prefect worker start --pool my-worker-pool --work-queue default
```

### 直接运行流

除了使用部署和调度，您还可以直接运行Python代码来执行流（这是测试功能的最简单方式）：

```bash
# 创建一个简单的Python脚本来运行流
cat > run_flow.py << 'EOF'
from prefect_demo.flows import data_processing_flow, batch_processing_flow

# 运行数据处理流
result = data_processing_flow("https://example.com/api/data")
print(result)

# 或运行批处理流
# result = batch_processing_flow(["https://example.com/api/data1", "https://example.com/api/data2"])
# print(result)
EOF

# 运行脚本
python run_flow.py
```

直接运行流时，Prefect会自动启动一个临时的服务器，完成后会自动关闭。

## Prefect UI 可视化界面

启动Prefect服务器后，您可以访问其内置的可视化界面来监控和管理所有流程和任务：

1. **访问UI**：启动服务器后，在浏览器中打开 http://localhost:4200 （或替换为您的服务器IP和端口）

2. **UI主要功能**：
   - 流程监控：查看所有流运行的状态和详细信息
   - 任务监控：查看任务执行情况、日志和状态
   - 部署管理：管理和触发已创建的部署
   - 工作池和队列：监控和管理工作池和队列
   - 日志查看：实时查看流和任务的日志

3. **流程视图**：
   - 可以看到流程的DAG（有向无环图）可视化
   - 任务依赖关系清晰展示
   - 任务状态用颜色标识（成功、失败、运行中等）

4. **触发流程**：
   - 可以从UI中手动触发部署的流程
   - 设置自定义参数进行运行

![Prefect UI示例](https://docs.prefect.io/latest/img/ui/flow-run.png)

## 分布式部署架构

在分布式环境中，推荐以下部署架构：

1. **Prefect Server**: 部署在中央服务器上
   - 管理工作流排队、调度和监控
   - 可以通过环境变量`PREFECT_API_URL`配置API地址
   - 提供可视化UI界面用于监控和管理

2. **Worker Nodes**: 部署在一个或多个工作节点上
   - 每个节点运行一个或多个worker进程
   - 所有worker连接到中央Prefect Server
   - 可以通过指定不同的工作队列（queues）来分配不同类型的任务

## 配置

配置可以通过以下方式设置：

1. 环境变量（推荐用于敏感信息）
2. 配置文件（位于`~/.prefect_demo_config.json`或`PREFECT_DEMO_CONFIG`环境变量指定的路径）

主要配置选项：

- `PREFECT_API_URL`: Prefect API服务器URL（例如：http://server-hostname:4200/api）
- `PREFECT_DEMO_CONFIG`: 配置文件路径

## 注意事项

- 这是一个演示项目，在生产环境中使用前请进行适当的安全加固和错误处理
- 对于生产部署，建议使用Docker容器或Kubernetes进行管理
- 请确保所有节点的时钟同步，以避免调度问题
- 本项目已针对Prefect 3.x版本进行了适配，API可能与旧版本不兼容
- 如果您在执行命令时遇到问题，请确保已经激活了正确的虚拟环境
