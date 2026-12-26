# Email Priority Evaluation Hierarchical Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a strict hierarchical evaluation of service failure, business impact, deadlines, and urgency.

## Possible Strategies
Evaluate conditions in this strict order:
1. Executive sender (e) → P0 if true
2. Urgent request (f) with a/b/d → P0 if true
3. Critical failure (a + b + c) → P0 if true
4. Deadline (d) → P1 if true
5. Workaround availability (c) → P2 if true
6. Default → P3

## Retrieved Lessons
- **Hierarchical-Email-Priority-Evaluation-Framework**: Conditions must be evaluated in strict order, with higher-priority conditions (e, f) overriding lower ones (d, c).
- **MX-mx01-h03**: When urgency (f) and business impact (b) are explicitly stated alongside a deadline (d), assign P0 even if a workaround exists (c).
- **MX-mx01-h04**: A deadline (d) alone is insufficient for P2 unless paired with urgency (f) or executive involvement (e).

## Execution Checklist
1. **Check for Executive Sender (e)**: If sender is an executive, assign P0 immediately.
2. **Check for Urgent Request (f)**: 
   - If "urgent" or "immediate action" is requested, check if paired with:
     - Service failure (a)
     - Business impact (b)
     - Deadline (d)
   - If any of these are true, assign P0. Otherwise, assign P2.
3. **Check for Critical Failure (a + b + c)**: 
   - If service failure (a), business impact (b), and no workaround (c) are all true, assign P0.
4. **Check for Deadline (d)**: 
   - If deadline is stated and no higher conditions apply, assign P1.
5. **Check for Workaround Availability (c)**: 
   - If workaround exists (c) and no higher conditions apply, assign P2.
6. **Default**: Assign P3 if no conditions apply.

## Cautions
- Strictly follow evaluation order; lower conditions (d, c) cannot override higher ones (e, f).
- Deadline (d) alone is insufficient for P1 or P2 unless paired with urgency (f) or executive involvement (e).
- Urgency (f) overrides normal scheduling even without a deadline.

Current observations and environment feedback always override this skill.