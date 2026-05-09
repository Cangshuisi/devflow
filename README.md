# DevFlow — Multi-Agent Collaborative Development System

> 基于多 Agent 协作的智能软件开发流水线，将需求到交付的全流程自动化。

## Overview / 概述

DevFlow decomposes the software development lifecycle into four specialized AI Agents that collaborate in a closed-loop pipeline:

| Agent | Role | Output |
|-------|------|--------|
| **Planner** | Requirements analysis & technical design | Design doc, API specs, DB schema |
| **Coder** | Code generation (Spring Boot / FastAPI) | Layered backend code |
| **Reviewer** | Security audit & code quality review | Structured review report |
| **Tester** | Unit & integration test generation | Test suites with coverage analysis |

**Pipeline**: Planner → Coder → Reviewer → Tester → (feedback loop back to Coder on failure)

## Architecture / 架构

```
┌─────────────────────────────────────────────────────┐
│                   Workflow Engine                     │
│                                                       │
│  ┌──────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐
│  │ Planner  │──▶│  Coder   │──▶│ Reviewer │──▶│  Tester  │
│  │  Agent   │   │  Agent   │   │  Agent   │   │  Agent   │
│  └──────────┘   └──────────┘   └──────────┘   └──────────┘
│       │                                               │
│       └───────────── Feedback Loop ◀─────────────────┘
│                    (fix → re-review → re-test)         │
└─────────────────────────────────────────────────────┘
```

## Quick Start

### Prerequisites
- Python 3.10+
- An API key for an LLM provider (Claude / GPT / MiMo)

### Installation

```bash
git clone https://github.com/YOUR_USERNAME/devflow.git
cd devflow
pip install -r requirements.txt
```

### Configuration

Copy the config template and edit it:

```bash
cp src/config/template.yaml src/config/settings.yaml
# Edit settings.yaml with your API key
```

### Usage

```bash
python main.py --task "Build a user management REST API with role-based access control"

# Output:
# 1. Planner generates technical design
# 2. Coder generates Spring Boot code
# 3. Reviewer audits the code
# 4. Tester generates test suites
# 5. Final delivery report
```

## Key Features

- **Multi-Agent Collaboration**: Four specialized agents with distinct responsibilities
- **Closed-Loop Feedback**: Automatic rework when review or test fails
- **Long-Chain Reasoning**: Cross-module dependency analysis
- **Extensible**: Add new agents (DocsWriter, Deployer, Monitor) via plugin interface
- **Multi-Model Support**: Works with Claude, GPT, DeepSeek, and MiMo models

## Token Consumption Estimates

| Scenario | Daily Token Usage |
|----------|-------------------|
| Light use (small features) | ~3M tokens |
| Normal development | ~8M tokens |
| Heavy use (cross-module refactor) | ~15-20M tokens |

## License

MIT
