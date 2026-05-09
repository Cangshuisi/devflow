#!/usr/bin/env python3
"""DevFlow — Multi-Agent Collaborative Development System.

Usage:
    python main.py --task "Build a user management REST API"
    python main.py --task "Design an order processing system" --stack "Python FastAPI"
"""

import argparse
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from src.workflow import WorkflowEngine


def main():
    parser = argparse.ArgumentParser(
        description="DevFlow — Multi-Agent Collaborative Development Pipeline"
    )
    parser.add_argument(
        "--task",
        type=str,
        required=True,
        help="Natural language description of the development task",
    )
    parser.add_argument(
        "--stack",
        type=str,
        default="Spring Boot 3 + MyBatis-Plus + MySQL",
        help="Target tech stack (default: Spring Boot 3)",
    )
    parser.add_argument(
        "--provider",
        type=str,
        default="claude",
        choices=["claude", "openai", "mimo", "deepseek"],
        help="LLM provider to use (default: claude)",
    )
    args = parser.parse_args()

    print("╔══════════════════════════════════════════════╗")
    print("║        DevFlow — Agent Pipeline v1.0         ║")
    print("║  Planner → Coder → Reviewer → Tester         ║")
    print("╚══════════════════════════════════════════════╝")
    print(f"\nTask: {args.task}")
    print(f"Stack: {args.stack}")
    print(f"Provider: {args.provider}\n")

    engine = WorkflowEngine(model_provider=args.provider)
    report = engine.run(task=args.task, tech_stack=args.stack)
    engine.print_report(report)

    return 0 if report.passed else 1


if __name__ == "__main__":
    sys.exit(main())
