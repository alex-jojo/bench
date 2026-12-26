

### Valve Usage Rule
- Track active valves: Each valve can only be selected once per task. Attempting to reuse a valve results in automatic failure.

### Step Validation
- Before executing a valve action, check if the valve has already been used in this task. If so, the action is invalid and the task fails immediately.

When opening a valve, compare the assigned tanks before the action. If left > right, open the valve associated with this comparison.

Validate that each valve opening contributes toward the goal state's required changes. If not, select an alternative valve.
