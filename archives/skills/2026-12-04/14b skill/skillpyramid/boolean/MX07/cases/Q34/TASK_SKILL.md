# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by evaluating three sequential conditions based on service failures, business impact, workaround availability, deadlines, sender role, and urgency requests.

## Possible Strategies
1. Evaluate condition 1: Service failure (a) AND business impact (b) AND no workaround (c)
2. If false, evaluate condition 2: Deadline (d) OR executive sender (e)
3. If false, evaluate condition 3: Urgent request (f)
4. If all false, default to P3

## Retrieved Lessons
- **email-priority-hierarchy-evaluation**: Conditions must be evaluated in strict sequence with higher-priority conditions overriding lower ones.
- **priority-evaluation-framework**: Explicit urgency (f) overrides lower-priority conditions unless constrained by sender directives.
- **MX-mx07-h12**: When f is true and b is true, even with a workaround (c is false) and no deadline (d is false), assign P2, not P1.

## Execution Checklist
1. **Check Condition 1**: Verify if (a AND b AND c) are all true. If yes, assign **P0**.
2. **Check Condition 2**: If Condition 1 is false, check if (d OR e) is true. If yes, assign **P1**.
3. **Check Condition 3**: If Conditions 1 and 2 are false, check if f is true. If yes, assign **P0**.
4. **Default**: If all conditions are false, assign **P3**.

## Cautions
- Ensure conditions are evaluated in strict order. Higher conditions override lower ones.
- Do not assume command availability if action_space is unspecified.
- In cases where f is true but Conditions 1 and 2 are false, assign P0 instead of defaulting to P3.
- When b is true but a or c are false, default to P1 unless overridden by other conditions.

Current observations and environment feedback always override this skill.