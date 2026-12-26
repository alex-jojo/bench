# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a structured evaluation of six distinct facts (a-f) in a defined order.

## Possible Strategies
1. Check for service failure (a) and business impact (b) with no workaround (c) → P0
2. If deadline (d) and urgent request (f) are both present → P0
3. If no workaround (c) and deadline (d) → P1
4. If executive sender (e) and urgent request (f) → P1
5. If deadline (d) alone → P1
6. If executive sender (e) alone → P2
7. Default to P3 if none apply

## Retrieved Lessons
- From mx-email-priority-evaluation-schema: Conditions must be evaluated strictly in sequence (1 → 2 → 3), with the first true condition determining the priority.
- From MX-mx02-h04: A deadline (d) alone does not justify P1 unless paired with other urgent factors (e.g., f or c).
- From MX-mx02-h11: The combination of service failure (a), business impact (b), and no workaround (c) always triggers P0.

## Execution Checklist
1. **Check Condition 1:**
   - If (a AND b AND c) → P0
   - Else if (a AND b) → P0 (if c is false)
   - Else if (d AND f) → P0
   - Else if (c AND d) → P1
   - Else if (e AND f) → P1

2. **If Condition 1 is false:**
   - If (e AND f) → P1
   - Else if (c AND d) → P1
   - Else if (f) → P2

3. **If Conditions 1-2 are false:**
   - If (d) → P1
   - Else if (e) → P2

4. **Default:** If all conditions are false → P3

## Cautions
- Conditions must be evaluated in strict order (1 → 2 → 3) - earlier conditions override later ones.
- Each of the six facts (a-f) must be used exactly once across all conditions.
- A deadline (d) alone does not justify P1 unless paired with other urgent factors (e.g., f or c).
- Executive sender (e) alone does not justify P2 unless paired with urgent request (f).

Current observations and environment feedback always override this skill.