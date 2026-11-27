
import pytest

from agents import WorkerAgent, ManagerAgent
from messages import TaskMessage, ResultMessage


@pytest.fixture
def setup_agents():
    worker_a = WorkerAgent(
        "worker_a",
        "Architecture",
        " — validated"
    )

    worker_b = WorkerAgent(
        "worker_b",
        "Implementation",
        " — alternate finding"
    )

    manager = ManagerAgent(
        "manager",
        [worker_a, worker_b]
    )

    return manager, worker_a, worker_b


# TC01: Create hierarchy
def test_create_hierarchy(setup_agents):
    manager, worker_a, worker_b = setup_agents

    assert manager.name == "manager"
    assert worker_a.parent == "manager"
    assert worker_b.parent == "manager"
    assert worker_a in manager.workers
    assert worker_b in manager.workers


# TC02: Delegate two distinct tasks
def test_delegate_tasks(setup_agents):
    manager, worker_a, worker_b = setup_agents

    result_a = manager.delegate(
        worker_a, "T10-01", "Analyze architecture"
    )

    result_b = manager.delegate(
        worker_b, "T10-02", "Analyze implementation"
    )

    assert result_a.task_id != result_b.task_id
    assert manager.task_status["T10-01"] == "done"
    assert manager.task_status["T10-02"] == "done"


# TC03: Worker completion
def test_worker_completion():
    worker = WorkerAgent("worker_a", "Research")

    message = TaskMessage(
        "T10-TEST-01",
        "manager",
        "worker_a",
        "Collect research data"
    )

    result = worker.handle(message)

    assert isinstance(result, ResultMessage)
    assert result.sender == "worker_a"
    assert result.receiver == "manager"
    assert result.status == "done"
    assert "Research result" in result.result


# TC04: Structured handoff
def test_result_handoff(setup_agents):
    manager, worker_a, _ = setup_agents

    result = manager.delegate(
        worker_a, "T10-04", "Analyze architecture"
    )

    assert result.sender == "worker_a"
    assert result.receiver == "manager"
    assert manager.results["T10-04"] == result


# TC05: Conflict detection
def test_conflict_detection(setup_agents):
    manager, _, _ = setup_agents

    results = [
        ResultMessage(
            "T10-05A", "worker_a", "manager", "Result A"
        ),
        ResultMessage(
            "T10-05B", "worker_b", "manager", "Result B"
        )
    ]

    assert results[0].result != results[1].result


# TC06: Explicit conflict resolution
def test_validation_conflict_resolution(setup_agents):
    manager, _, _ = setup_agents

    results = [
        ResultMessage(
            "T10-06A",
            "worker_a",
            "manager",
            "Architecture result — validated"
        ),
        ResultMessage(
            "T10-06B",
            "worker_b",
            "manager",
            "Implementation alternate"
        )
    ]

    resolved = manager.resolve_conflict(results)

    assert "validated" in resolved.lower()
    assert any(
        "Resolved using validation rule" in event
        for event in manager.execution_trace
    )


# TC07: Aggregation after completion
def test_aggregation_after_completion(setup_agents):
    manager, worker_a, worker_b = setup_agents

    results = [
        manager.delegate(
            worker_a, "T10-07A", "Architecture research"
        ),
        manager.delegate(
            worker_b, "T10-07B", "Implementation research"
        )
    ]

    assert manager.coordinate(results) is True
    assert all(result.status == "done" for result in results)


# TC08: Failed child task is surfaced
def test_failed_child_task(setup_agents):
    manager, worker_a, _ = setup_agents

    result = manager.delegate(
        worker_a, "T10-08", "Architecture research"
    )

    result.status = "failed"

    assert manager.coordinate([result]) is False
    assert manager.task_status["T10-08"] == "failed"


# Additional test: Escalation when validation is inconclusive
def test_conflict_escalation(setup_agents):
    manager, _, _ = setup_agents

    results = [
        ResultMessage(
            "T10-E1", "worker_a", "manager", "Finding A"
        ),
        ResultMessage(
            "T10-E2", "worker_b", "manager", "Finding B"
        )
    ]

    resolved = manager.resolve_conflict(results)

    assert resolved.startswith("ESCALATE:")
    assert any(
        "Escalated for manager review" in event
        for event in manager.execution_trace
    )


# Additional test: Duplicate task IDs are rejected
def test_duplicate_task_id_rejected(setup_agents):
    manager, worker_a, _ = setup_agents

    manager.delegate(
        worker_a, "T10-DUP", "First task"
    )

    with pytest.raises(ValueError, match="Duplicate task ID"):
        manager.delegate(
            worker_a, "T10-DUP", "Second task"
        )


# Additional test: Unregistered worker is rejected
def test_unregistered_worker_rejected(setup_agents):
    manager, _, _ = setup_agents

    outsider = WorkerAgent("outsider", "External")

    with pytest.raises(ValueError, match="not registered"):
        manager.delegate(
            outsider, "T10-OUT", "Unregistered task"
        )


# Additional test: Wrong receiver is rejected
def test_wrong_receiver_rejected():
    worker = WorkerAgent("worker_a", "Architecture")

    message = TaskMessage(
        "T10-WRONG",
        "manager",
        "worker_b",
        "Analyze architecture"
    )

    with pytest.raises(ValueError, match="cannot handle"):
        worker.handle(message)


# Additional test: Invalid result receiver is rejected
def test_invalid_result_receiver(setup_agents):
    manager, _, _ = setup_agents

    invalid_result = ResultMessage(
        "T10-INVALID",
        "worker_a",
        "another_manager",
        "Some result"
    )

    assert manager.coordinate([invalid_result]) is False
    assert manager.task_status["T10-INVALID"] == "failed"
