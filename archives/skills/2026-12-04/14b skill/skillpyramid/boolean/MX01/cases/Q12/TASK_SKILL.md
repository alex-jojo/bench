# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of service failures, business impact, deadlines, executive involvement, and urgency flags.

## Possible Strategies
Evaluate conditions in strict priority order: 
1. Executive override (e) → P0
2. Urgency with critical factors (f + a/b/d) → P0 or P2
3. Critical failure (a + b + c) → P0
4. Deadline (d) → P1
5. Workaround availability (c) → P2
6. Default → P3

## Retrieved Lessons
- **Hierarchical-Email-Priority-Evaluation-Framework**: Executive involvement (e) and urgency flags (f) override all other conditions.
- **MX-mx01-h04**: Deadlines (d) alone are insufficient for P2 unless paired with urgency or executive involvement.
- **MX-mx01-h03**: Urgency (f) + deadline (d) + business impact (b) consistently triggers P0.

## Execution Checklist
1. **Check for Executive Override (e)**: 
   - If sender is an executive (e = true), assign **P0** immediately.
2. **Check for Urgency (f)**: 
   - If sender explicitly requests urgent action (f = true), evaluate:
     - If paired with **a** (service failure), **b** (business impact), or **d** (deadline), assign **P0**.
     - If f is true but no critical factors, assign **P2**.
3. **Check for Critical Failure (a + b + c)**: 
   - If service failure (a), business impact (b), and no workaround (c) all true, assign **P0**.
4. **Check for Deadline (d)**: 
   - If deadline is stated (d = true) and no higher conditions apply, assign **P1**.
5. **Check for Workaround Availability (c)**: 
   - If workaround exists (c = true) and no higher conditions apply, assign **P2**.
6. **Default**: 
   - If none of the above apply, assign **P3**.

## Cautions
- Strictly follow evaluation order: higher-priority conditions (e, f) override lower ones (d, c).
- Do not assume urgency (f) from near deadlines or business impact alone.
- Default to P3 only when no conditions are explicitly met.

Current observations and environment feedback always override this skill.