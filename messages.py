
from dataclasses import dataclass


@dataclass
class TaskMessage:
    """
    Structured message sent from a parent agent
    to a child agent.
    """

    task_id: str
    sender: str
    receiver: str
    task: str
    status: str = "assigned"


@dataclass
class ResultMessage:
    """
    Structured result returned from a child agent
    to its parent agent.
    """

    task_id: str
    sender: str
    receiver: str
    result: str
    status: str = "done"
