
from messages import TaskMessage, ResultMessage


class WorkerAgent:
    """
    Executes a specific task and returns a structured result.
    """

    def __init__(self, name, role, result_suffix=""):
        self.name = name
        self.role = role
        self.result_suffix = result_suffix
        self.parent = None

    def handle(self, message: TaskMessage) -> ResultMessage:
        """
        Receive a task message and return a result message.
        """

        if message.receiver != self.name:
            raise ValueError(
                f"{self.name} cannot handle a task assigned to "
                f"{message.receiver}"
            )

        print(f"[HANDOFF] {message.sender} -> {self.name}")
        print(f"[TASK] {message.task}")

        result = (
            f"{self.role} result for '{message.task}'"
            f"{self.result_suffix}"
        )

        return ResultMessage(
            task_id=message.task_id,
            sender=self.name,
            receiver=message.sender,
            result=result,
            status="done"
        )


class ManagerAgent:
    """
    Coordinates workers, delegates tasks, tracks completion,
    and resolves conflicting results.
    """

    def __init__(self, name, workers):
        self.name = name
        self.workers = workers
        self.task_status = {}
        self.results = {}
        self.execution_trace = []

        # Establish parent-child relationships.
        for worker in self.workers:
            worker.parent = self.name

    def delegate(self, worker, task_id, task):
        """
        Assign a task to a registered worker and receive its result.
        """

        if worker not in self.workers:
            raise ValueError(
                f"{worker.name} is not registered with {self.name}"
            )

        if task_id in self.task_status:
            raise ValueError(f"Duplicate task ID: {task_id}")

        message = TaskMessage(
            task_id=task_id,
            sender=self.name,
            receiver=worker.name,
            task=task
        )

        self.task_status[task_id] = "assigned"
        self.execution_trace.append(
            f"[DELEGATE] {self.name} -> {worker.name}: {task_id}"
        )

        result = worker.handle(message)

        self.task_status[task_id] = result.status
        self.results[task_id] = result

        self.execution_trace.append(
            f"[HANDOFF] {worker.name} -> {self.name}: {task_id}"
        )

        return result

    def coordinate(self, results):
        """
        Check worker completion and coordinate returned results.
        """

        for result in results:
            if result.receiver != self.name:
                self.task_status[result.task_id] = "failed"
                print(
                    f"[FAILURE] Invalid result receiver: "
                    f"{result.task_id}"
                )
                return False

            if result.status != "done":
                self.task_status[result.task_id] = "failed"
                print(f"[FAILURE] {result.task_id}")
                return False

            self.task_status[result.task_id] = "done"

            print(
                f"[RESULT] {result.sender} -> {result.receiver}: "
                f"{result.result}"
            )

        return True

    def resolve_conflict(self, results):
        """
        Prefer exactly one result containing 'validated'.
        Otherwise escalate the conflict for manager review.
        """

        if not results:
            raise ValueError("Cannot resolve an empty result list")

        values = [result.result for result in results]

        # No conflict: all results match.
        if len(set(values)) == 1:
            self.execution_trace.append(
                "[CONFLICT] No conflict: results match"
            )
            return values[0]

        # Explicit validation rule.
        validated = [
            value for value in values
            if "validated" in value.lower()
        ]

        if len(validated) == 1:
            self.execution_trace.append(
                "[CONFLICT] Resolved using validation rule"
            )
            print("[CONFLICT] Resolved using validation rule")
            return validated[0]

        # Escalation when the validation rule is inconclusive.
        self.execution_trace.append(
            "[CONFLICT] Escalated for manager review"
        )
        print("[CONFLICT] Escalated for manager review")

        return "ESCALATE: conflicting results require review"
