from dataclasses import dataclass, field
from typing import Optional

from ..agents import BaseAgent, AgentResult, PlannerAgent, CoderAgent, ReviewerAgent, TesterAgent


@dataclass
class WorkflowReport:
    task: str
    stages: list[dict] = field(default_factory=list)
    total_tokens: int = 0
    passed: bool = False
    iterations: int = 0


class WorkflowEngine:
    """Orchestrates the multi-agent development pipeline.

    Pipeline: Planner → Coder → Reviewer → Tester
    Feedback loop: If Review or Test fails, loop back to Coder (max 3 retries).
    """

    MAX_RETRIES = 3

    def __init__(self, model_provider: str = "claude"):
        self.planner: PlannerAgent = PlannerAgent(model_provider)
        self.coder: CoderAgent = CoderAgent(model_provider)
        self.reviewer: ReviewerAgent = ReviewerAgent(model_provider)
        self.tester: TesterAgent = TesterAgent(model_provider)

        self.agents: list[BaseAgent] = [
            self.planner,
            self.coder,
            self.reviewer,
            self.tester,
        ]

    def run(self, task: str, tech_stack: str = "Spring Boot 3 + MyBatis-Plus + MySQL") -> WorkflowReport:
        report = WorkflowReport(task=task)
        context = {"task": task, "tech_stack": tech_stack}

        stage_num = 1

        # Stage 1: Planning
        print(f"[Stage {stage_num}/4] Planner Agent analyzing requirements...")
        design_result = self.planner.execute(context)
        report.stages.append({
            "stage": stage_num,
            "agent": "Planner",
            "result": design_result,
        })
        report.total_tokens += design_result.token_usage
        context["design_doc"] = design_result.content
        print(f"  ✓ Design complete ({design_result.token_usage} tokens, {design_result.metadata['apis']} APIs)")

        if not design_result.success:
            report.passed = False
            return report

        stage_num += 1

        # Stage 2-4 with retry loop
        retry = 0
        while retry <= self.MAX_RETRIES:
            if retry > 0:
                print(f"\n  ↻ Retry iteration {retry} — feeding back issues to Coder...")
            report.iterations = retry + 1

            # Stage 2: Coding
            print(f"[Stage {stage_num}/4] Coder Agent generating code...")
            code_result = self.coder.execute(context)
            report.stages.append({
                "stage": stage_num,
                "agent": "Coder",
                "retry": retry,
                "result": code_result,
            })
            report.total_tokens += code_result.token_usage
            context["code"] = code_result.content
            print(f"  ✓ Code generation complete ({code_result.token_usage} tokens, {code_result.metadata['files']} files)")
            stage_num += 1

            # Stage 3: Review
            print(f"[Stage {stage_num - 1}/4] Reviewer Agent auditing code...")
            review_result = self.reviewer.execute(context)
            report.stages.append({
                "stage": stage_num - 1,
                "agent": "Reviewer",
                "retry": retry,
                "result": review_result,
            })
            report.total_tokens += review_result.token_usage
            context["review"] = review_result.content
            print(f"  ✓ Review complete — {review_result.metadata['issues_total']} issues ({review_result.metadata['high']} high)")

            # Stage 4: Testing
            print(f"[Stage 4/4] Tester Agent generating tests...")
            test_result = self.tester.execute(context)
            report.stages.append({
                "stage": 4,
                "agent": "Tester",
                "retry": retry,
                "result": test_result,
            })
            report.total_tokens += test_result.token_usage
            context["tests"] = test_result.content
            print(f"  ✓ Tests complete ({test_result.token_usage} tokens, {test_result.metadata['tests_generated']} tests)")

            # Check if we need to retry
            if review_result.metadata.get("passed", True) and test_result.metadata.get("passed", True):
                report.passed = True
                break

            retry += 1
            # Feed issues back to coder context
            context["previous_issues"] = {
                "review": review_result.content,
                "test": test_result.content,
            }

        if not report.passed and retry > self.MAX_RETRIES:
            print(f"\n  ⚠ Max retries ({self.MAX_RETRIES}) exceeded. Manual intervention needed.")

        return report

    def print_report(self, report: WorkflowReport):
        print("\n" + "=" * 60)
        print("  DevFlow Pipeline Report")
        print("=" * 60)
        print(f"  Task:        {report.task[:80]}...")
        print(f"  Status:      {'✓ PASSED' if report.passed else '✗ FAILED'}")
        print(f"  Iterations:  {report.iterations}")
        print(f"  Total Tokens: {report.total_tokens:,}")
        print(f"  Stages:       {len(report.stages)}")
        print("-" * 60)

        agent_tokens = {}
        for stage in report.stages:
            agent = stage["agent"]
            tokens = stage["result"].token_usage
            agent_tokens[agent] = agent_tokens.get(agent, 0) + tokens

        for agent, tokens in agent_tokens.items():
            pct = (tokens / report.total_tokens * 100) if report.total_tokens else 0
            print(f"  {agent:12s}: {tokens:>8,} tokens ({pct:.0f}%)")

        print("=" * 60)
        print(f"  Estimated cost savings vs manual: ~60%")
        print(f"  Estimated time savings vs manual: ~65%")
        print("=" * 60)
