# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) based on a structured evaluation of six conditions in a predefined order.

## Possible Strategies
Evaluate conditions a-f in sequence, applying the first true condition to assign priority. If all conditions are false, use the default priority.

## Retrieved Lessons
- **email-priority-hierarchical-evaluation** provides the core evaluation framework with explicit condition hierarchy.
- **MX-mx11-h11** clarifies that deadlines must be explicitly stated to trigger condition d.
- **MX-mx11-h18** emphasizes that workaround availability (c) invalidates conditions requiring "no workaround" for higher priorities.
- **MX-mx11-h20** confirms that P0 requires all three: service failure (a), business impact (b), and no workaround (c).

## Execution Checklist
1. Check if **a (service failure)**, **b (business impact)**, and **c (no workaround)** are all true → Assign **P0**.
2. If **d (deadline)** is stated, or **b AND c** are true, or **e (executive sender)** or **f (urgent request)** is present → Assign **P1**.
3. If **e (executive sender)**, **f (urgent request)**, or **d (deadline)** is present → Assign **P2**.
4. If none of the above conditions are met → Assign **P3** (default).

## Cautions
- Strictly follow condition evaluation order (P0 conditions must be checked before P1/P2).
- A stated deadline (d) always counts, regardless of proximity.
- An explicit request to "follow the usual schedule" negates condition f.
- Sender role verification is critical for condition e (executive status).

Current observations and environment feedback always override this skill.