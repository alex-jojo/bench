# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency by applying a strict hierarchical evaluation of six factual conditions (service failure, business impact, workaround availability, deadline, executive sender, urgent request) to assign the correct priority (P0-P3).

## Possible Strategies
Evaluate conditions in strict order: 
1. P0 if **service failure (a)** and **business impact (b)** are both true.
2. P1 if **deadline (d)** and **urgent request (f)** are both true.
3. P2 if **executive sender (e)** is true, or **business impact (b)** with **no workaround (c)**, or **deadline (d)** with **urgent request (f)**.
4. Default to P3 if none apply.

## Retrieved Lessons
- From `email-priority-hierarchical-evaluation`: P0 is triggered by service failure (a) and business impact (b), regardless of other factors.
- From `MX-mx06-h10`: Even if customer is unaffected (¬b) or a workaround exists (¬c), P0 is assigned if a, d, and f are all true.
- From `MX-mx06-h16`: When a, d, and e are true but f is false, P1 is appropriate.

## Execution Checklist
1. **Check for P0**:
   - Confirm **a (service failure)** and **b (business impact)** are both true.
   - If true, assign **P0** (highest priority) and stop further checks.

2. **Check for P1**:
   - If P0 not met, check if **d (deadline)** and **f (urgent request)** are both true.
   - If true, assign **P1** and stop further checks.

3. **Check for P2**:
   - If P0/P1 not met, check if:
     - **e (executive sender)** is true, OR
     - **b (business impact)** with **c (no workaround)**, OR
     - **d (deadline)** with **f (urgent request)**.
   - If any condition is true, assign **P2**.

4. **Default to P3**:
   - If none of the above conditions are met, assign **P3** (lowest priority).

## Cautions
- Conditions must be evaluated **in strict order**; earlier matches override later ones.
- A **deadline (d)** alone does not trigger P1 unless paired with **urgent request (f)**.
- **"Follow the usual schedule"** explicitly negates **f (urgent request)**, even if a deadline is near.
- Ensure each of the six facts (a-f) is used **exactly once** across conditions.

Current observations and environment feedback always override this skill.