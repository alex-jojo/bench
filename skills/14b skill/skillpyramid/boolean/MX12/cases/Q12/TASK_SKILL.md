# Email Priority Hierarchy Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email urgency (P0-P3) using a structured, condition-based hierarchy that prioritizes service failures, customer impact, and explicit urgency requests over deadlines and sender roles.

## Possible Strategies
1. **Sequential Condition Evaluation**: Check for service failure + customer impact + no workaround (P0), then customer impact + executive sender (P1), then no workaround + urgent request (P2).
2. **Deadline Evaluation**: If no higher conditions match, check for deadline + executive sender (P1) or urgent request (P0).
3. **Default to P3**: If no conditions match, assign the lowest priority.

## Retrieved Lessons
- **email-priority-determination-via-condition-hierarchy**: Conditions are evaluated in strict order: (a AND b AND c) → P0, (b AND e) → P1, (c AND f) → P2, then (d AND e) → P1, f → P0.
- **MX-mx12-h14**: A deadline (d) and executive sender (e) do not alone justify P0 without service failure (a).
- **MX-mx12-h04**: A deadline (d) alone may justify P2 if no higher conditions are met.

## Execution Checklist
1. **Check Condition (a AND b AND c)**: 
   - If true, assign **P0**.
   - If false, proceed.
2. **Check Condition (b AND e)**:
   - If true, assign **P1**.
   - If false, proceed.
3. **Check Condition (c AND f)**:
   - If true, assign **P2**.
   - If false, proceed.
4. **Check Condition (d AND e)**:
   - If true, assign **P1**.
   - If false, proceed.
5. **Check Condition (f)**:
   - If true, assign **P0**.
   - If false, proceed.
6. **Default to P3**: If none of the above conditions are met.

## Cautions
- **Condition Order Matters**: Always evaluate conditions in the specified sequence. Higher-priority conditions (e.g., service failure) override lower ones (e.g., deadlines).
- **Urgent Request (f)**: Overrides deadlines (d) only if explicitly stated (e.g., "This is urgent").
- **Executive Sender (e)**: Alone does not justify P0 unless combined with other urgency factors.
- **Customer Impact (b)**: Must be explicitly confirmed (e.g., "business is affected") to trigger higher priorities.

Current observations and environment feedback always override this skill.