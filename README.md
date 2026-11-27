# Topic 10 – Hierarchical Multi-Agent Assessment

## Project Overview

This project implements a hierarchical multi-agent system in Python. A Manager Agent coordinates two specialized Worker Agents, delegates tasks, receives structured results, tracks task completion, and resolves conflicting findings.

The implementation demonstrates parent-child agent relationships, structured communication, task delegation, result coordination, conflict resolution, and execution evidence generation.

## Objectives

- Build a Manager Agent with two registered Worker Agents.
- Establish parent-child relationships between agents.
- Use structured `TaskMessage` and `ResultMessage` objects for communication.
- Delegate independent tasks to specialized workers.
- Track task status and coordinate returned results.
- Resolve conflicting results using a validation-based rule.
- Escalate conflicts when the validation rule is inconclusive.
- Test normal workflows, failures, and edge cases.

## Project Structure

```text
Hierarchical_Agent_Assessment/
│
├── agents.py
├── messages.py
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── tests/
│   └── test_hierarchy.py
│
└── outputs/
    └── execution_evidence.json
```

## System Architecture

The system contains three agents:

1. **Manager Agent:** Coordinates the workflow, delegates tasks, tracks completion, receives worker results, and resolves conflicts.
2. **Architecture Worker:** Handles architecture-related analysis and returns a validated finding.
3. **Implementation Worker:** Handles implementation-related analysis and returns an alternate finding.

The Manager establishes parent-child relationships with both workers.

## Workflow

1. Initialize the Manager Agent and two Worker Agents.
2. Register the workers under the Manager.
3. Delegate an architecture task to the first worker.
4. Delegate an implementation task to the second worker.
5. Receive structured results from both workers.
6. Validate and coordinate the returned results.
7. Resolve conflicting findings.
8. Display task statuses and execution traces.
9. Save structured execution evidence as JSON.

## Conflict Resolution

The Manager applies the following rule:

- If all results match, return the common result.
- If results differ and exactly one contains the word `validated`, select that result.
- Otherwise, escalate the conflict for Manager review.

## Implementation Details

| File | Responsibility |
|---|---|
| `messages.py` | Defines structured task and result messages |
| `agents.py` | Implements Manager and Worker agent behavior |
| `main.py` | Executes the hierarchical workflow and saves evidence |
| `tests/test_hierarchy.py` | Tests hierarchy, delegation, coordination, and edge cases |
| `outputs/execution_evidence.json` | Stores workflow results and execution traces |

## Installation and Execution

Activate the project's virtual environment, then install dependencies:

```cmd
pip install -r requirements.txt
```

Run the application:

```cmd
python main.py
```

Run automated tests:

```cmd
python -m pytest -v
```

## Testing Results

The implementation was verified with **13 passing automated tests**.

The tests cover:

- Agent hierarchy initialization
- Task delegation
- Worker completion
- Structured result handoff
- Conflict detection
- Validation-based conflict resolution
- Result coordination
- Failed task handling
- Conflict escalation
- Duplicate task ID rejection
- Unregistered worker rejection
- Incorrect task receiver rejection
- Invalid result receiver rejection

Latest test result:

```text
13 passed in 0.03s
```

## Execution Evidence

Running `main.py` automatically generates:

`outputs/execution_evidence.json`

The evidence file records:

- Manager and worker hierarchy
- Worker roles and parent relationships
- Structured worker results
- Task completion statuses
- Consolidated final result
- Execution trace events

This provides a persistent record of the workflow beyond terminal output.

## Reflection

Building this hierarchical multi-agent system helped me understand how multiple specialized agents can collaborate through a central coordinating agent. Instead of assigning every responsibility to one agent, the system divides work into smaller tasks and delegates them to workers based on their roles.

One important learning outcome was implementing structured communication using `TaskMessage` and `ResultMessage` dataclasses. These message objects make task assignment and result handoff more organized because each message carries information such as task ID, sender, receiver, result, and status.

I also learned how to establish parent-child relationships between agents and how a Manager can maintain responsibility for the complete workflow. The Manager delegates independent tasks, receives results, checks their status, and coordinates the responses.

Conflict resolution was another important part of this activity. I implemented a validation-based rule in which the Manager selects a result when exactly one result contains the validation indicator. When the rule cannot determine a preferred result, the system escalates the conflict for further review. This helped me understand why multi-agent systems need clear coordination and decision-making rules.

Testing the implementation improved my understanding of failure handling and edge cases. I tested duplicate task IDs, unregistered workers, incorrect receivers, failed results, and inconclusive conflicts. All 13 automated tests passed.

Finally, I improved the workflow by saving execution evidence in JSON format. This makes the system easier to inspect, debug, and demonstrate. Overall, this activity strengthened my practical understanding of hierarchical agent architecture, task delegation, structured communication, coordination, conflict resolution, and automated testing.

## Conclusion

The project successfully demonstrates a working hierarchical multi-agent workflow with one Manager Agent and two Worker Agents. It includes structured communication, task tracking, result coordination, conflict resolution, automated testing, and persistent execution evidence.