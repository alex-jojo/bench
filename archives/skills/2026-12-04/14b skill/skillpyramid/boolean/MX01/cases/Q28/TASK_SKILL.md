# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of service failure, business impact, deadlines, and sender urgency.

## Possible Strategies
Evaluate conditions in strict order: 
1. Executive sender (e) → P0
2. Urgent request (f) with a/b/d → P0 or P2
3. Critical failure (a + b + c) → P0
4. Deadline (d) → P1
5. Workaround (c) → P2
6. Default → P3

## Retrieved Lessons
- **Hierarchical-Email-Priority-Evaluation-Framework**: Conditions must be checked in strict order with higher-priority conditions (e, f) overriding lower ones (d, c).
- **MX-mx01-h03**: Workaround availability (c) does not negate urgency when paired with business impact (b) and deadlines (d).
- **MX-mx01-h04**: Deadlines (d) alone are insufficient for P2 without urgency (f) or executive sender (e).

## Execution Checklist
1. **Check for executive sender (e)**: If true, assign P0 immediately.
2. **Check for urgent request (f)**: 
   - If true and paired with service failure (a), business impact (b), or deadline (d), assign P0.
   - If true but no higher conditions apply, assign P2.
3. **Check for critical failure (a + b + c)**: 
   - If all true, assign P0.
4. **Check for deadline (d)**: 
   - If true and no higher conditions apply, assign P1.
5. **Check for workaround availability (c)**: 
   - If true and no higher conditions apply, assign P2.
6. **Default**: Assign P3 if none of the above conditions apply.

## Cautions
- Strict evaluation order is required; lower-priority conditions (d, c) cannot override higher ones (e, f).
- Deadlines (d) alone are insufficient for P1 or P2 without urgency (f) or executive sender (e).
- Default to P3 only when no conditions are explicitly met.

Current observations and environment feedback always override this skill.