
import json
from dataclasses import asdict
from pathlib import Path

from agents import WorkerAgent, ManagerAgent


def main():
    print("=" * 65)
    print("TOPIC 10 - HIERARCHICAL MULTI-AGENT ASSESSMENT")
    print("=" * 65)

    # 1. Create Worker Agents
    architecture = WorkerAgent(
        name="worker_architecture",
        role="Architecture",
        result_suffix=(
            " — hierarchy uses parent-child delegation; validated"
        )
    )

    implementation = WorkerAgent(
        name="worker_implementation",
        role="Implementation",
        result_suffix=(
            " — implementation provides an alternate finding"
        )
    )

    # 2. Create Manager and establish hierarchy
    manager = ManagerAgent(
        name="manager",
        workers=[architecture, implementation]
    )

    print("\n[1] AGENT HIERARCHY")
    print("Manager:", manager.name)
    print("  |")
    print("  |--", architecture.name)
    print("  |--", implementation.name)

    # 3. Delegate tasks
    print("\n[2] TASK DELEGATION")

    results = [
        manager.delegate(
            architecture,
            "T10-01",
            "Analyze the agent hierarchy and architecture"
        ),
        manager.delegate(
            implementation,
            "T10-02",
            "Analyze the implementation approach"
        )
    ]

    # 4. Coordinate results
    print("\n[3] RESULT HANDOFF AND COORDINATION")

    completed = manager.coordinate(results)

    # 5. Resolve conflicts
    print("\n[4] CONFLICT RESOLUTION")

    if completed:
        final_result = manager.resolve_conflict(results)
        print("\n[FINAL] Consolidated response:")
        print(final_result)
    else:
        final_result = "Workflow incomplete"
        print("\n[FINAL]", final_result)

    # 6. Display task statuses
    print("\n[5] TASK STATUS")

    for task_id, status in manager.task_status.items():
        print(f"{task_id}: {status}")

    # 7. Display execution trace
    print("\n[6] EXECUTION TRACE")

    for event in manager.execution_trace:
        print(event)

    # 8. Save structured evidence
    evidence = {
        "manager": manager.name,
        "hierarchy": {
            "manager": manager.name,
            "workers": [
                {
                    "name": worker.name,
                    "role": worker.role,
                    "parent": worker.parent
                }
                for worker in manager.workers
            ]
        },
        "results": [
            asdict(result) for result in results
        ],
        "task_status": manager.task_status,
        "final_result": final_result,
        "execution_trace": manager.execution_trace
    }

    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "execution_evidence.json"

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(evidence, file, indent=4)

    print("\n[7] EVIDENCE")
    print("Saved to:", output_file)

    print("\n" + "=" * 65)
    print("HIERARCHICAL WORKFLOW COMPLETED")
    print("=" * 65)


if __name__ == "__main__":
    main()
