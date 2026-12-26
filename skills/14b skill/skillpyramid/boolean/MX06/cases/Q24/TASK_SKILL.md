# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority level (P0-P3) for service-related emails based on a structured evaluation of conditions in sequence, using facts a-f (service failure, business impact, workaround availability, deadline, executive sender, urgent request).

## Possible Strategies
Evaluate three ordered conditions using the facts a-f:
1. **Condition 1 (P0):** Service failure (a) **and** business impact (b) are both true.
2. **Condition 2 (P1):** No workaround (c) **and** deadline (d) are both true.
3. **Condition 3 (P2):** Deadline (d) **or** urgent request (f) is true.
4. **Default (P3):** If none of the above conditions are met.

## Retrieved Lessons
- **hierarchical-priority-evaluation-framework** provides the condition evaluation structure, emphasizing strict sequential evaluation of (a AND b) → P0, (c AND d) → P1, (d OR f) → P2.
- **priority-assignment-framework** confirms that executive sender (e) and urgency (f) modify evaluations but do not override the primary condition hierarchy.
- **MX-mx06-h03** illustrates that when a service failure (a) is reported but business is unaffected (b = false), the priority defaults to P2 if an urgent request (f) is present.

## Execution Checklist
1. **Identify facts from email:**
   - a (service failure): True
   - b (business affected): False
   - c (no workaround): True
   - d (deadline): False
   - e (executive sender): True
   - f (urgent request): True

2. **Evaluate conditions in sequence:**
   - **Condition 1 (a AND b):** False (b = false)
   - **Condition 2 (c AND d):** False (d = false)
   - **Condition 3 (d OR f):** True (f = true)

3. **Assign priority:**
   - First true condition is **Condition 3** → Assign **P2**.

## Cautions
- Conditions must be evaluated **in strict order**; skipping or reordering conditions may lead to incorrect priority assignments.
- **Executive sender (e)** and **urgent request (f)** influence urgency but do not override the condition hierarchy. For example, e = true does not elevate P2 to P1 unless conditions 1 or 2 are met.
- Default to **P3** only when no conditions are met. Avoid assuming P0 or P1 unless the corresponding conditions are explicitly satisfied.

Current observations and environment feedback always override this skill.