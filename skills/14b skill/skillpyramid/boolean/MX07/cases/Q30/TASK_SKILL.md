# Email Priority Evaluation Hierarchy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of service failures, business impact, deadlines, and urgency requests, following strict precedence rules.

## Possible Strategies
1. **P0 Check**: If service failure (a), business impact (b), no workaround (c), and deadline (d) are all true → assign P0.
2. **P1 Check**: If executive sender (e), deadline (d), or urgent request (f) is true → assign P1.
3. **P1 Check**: If business impact (b) and no workaround (c) are true → assign P1.
4. **P0 Check**: If urgent request (f) is true (even without other conditions) → assign P0.
5. **P1 Check**: If no workaround (c) and deadline (d) are true → assign P1.
6. **P1 Check**: If business impact (b) is true (regardless of other factors) → assign P1.
7. **Default**: If none apply → assign P3.

## Retrieved Lessons
- **email-priority-hierarchy-evaluation**: Sequential condition evaluation with strict precedence (e.g., P0 triggers override lower conditions).
- **MX-mx07-h12**: Urgent requests (f) with business impact (b) and no workaround (c) justify P2 unless service failure (a) is also present (which triggers P0).
- **MX-mx07-h16**: Deadline (d) and urgent request (f) together trigger P0 regardless of workaround status (c).

## Execution Checklist
1. **Check for P0**: Confirm if all of a (service failure), b (business impact), c (no workaround), and d (deadline) are true. If yes → assign **P0**.
2. **Check for P1**: If e (executive sender), d (deadline), or f (urgent request) is true → assign **P1**.
3. **Check for P1**: If b (business impact) and c (no workaround) are true → assign **P1**.
4. **Check for P0**: If f (urgent request) is true (even without other conditions) → assign **P0**.
5. **Check for P1**: If c (no workaround) and d (deadline) are true → assign **P1**.
6. **Check for P1**: If b (business impact) is true (regardless of other factors) → assign **P1**.
7. **Default**: If none of the above apply → assign **P3**.

## Cautions
- Conditions must be evaluated in strict sequence (1–7). Higher-priority conditions override lower ones.
- Executive status (e) only influences priority when combined with urgency (f) or deadlines (d).
- Explicit urgency (f) overrides lower-priority conditions unless explicitly constrained by sender directives.
- Deadlines (d) are always counted but may be overridden by higher conditions.
- If a retrieved skill's action is not present in the current action space, describe the goal without naming the command.

Current observations and environment feedback always override this skill.