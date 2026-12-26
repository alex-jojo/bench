# Email Priority Determination via Hierarchical Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) by sequentially evaluating explicit conditions about service status, customer impact, deadlines, and sender role.

## Possible Strategies
1. Evaluate conditions in strict order: a (service failure) → b (customer impact) → c (no workaround) → d (deadline) → e (executive sender) → f (urgent request).
2. Assign priority based on the first true condition:
   - (a AND b AND c) → P0
   - (b AND e) → P1
   - (c AND f) → P2
   - (d AND e) → P1
   - f → P0
3. Default to P3 if no conditions match.

## Retrieved Lessons
- **email-priority-determination-via-condition-hierarchy**: Conditions must be evaluated in strict sequence (a → b → c → d → e → f). Overrides depend on explicit policy (e.g., f alone can trigger P0).
- **MX-mx12-h14**: (d AND e) alone does not guarantee P0 without service failure (a). Avoid assuming P0 from (d AND e) without a service failure.
- **MX-mx12-h04**: A deadline (d) alone may justify P2 if no higher conditions apply, but this conflicts with hierarchical rules requiring explicit combination with other factors.

## Execution Checklist
1. **Check for service failure (a)**:
   - If true, check if **customer impact (b)** is also true.
     - If true, check if **no workaround (c)** is true.
       - If all three (a AND b AND c) are true → **Assign P0**.
       - If any is false, proceed to next condition.
2. **Check for customer impact (b) AND executive sender (e)**:
   - If true → **Assign P1**.
3. **Check for no workaround (c) AND urgent request (f)**:
   - If true → **Assign P2**.
4. **Check for deadline (d) AND executive sender (e)**:
   - If true → **Assign P1**.
5. **Check for urgent request (f)**:
   - If true → **Assign P0**.
6. **If none apply** → **Assign P3**.

## Cautions
- Conditions must be evaluated **strictly in sequence**. Higher-priority conditions cannot be skipped.
- **(d AND e)** may map to P1 but **not P0** unless combined with service failure (a).
- **f** (urgent request) alone can trigger P0, but **(d AND e)** alone does not guarantee P0.
- Ensure all six facts (a-f) are uniquely allocated across conditions; no overlaps or omissions.

Current observations and environment feedback always override this skill.