# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority (P0-P3) by checking conditions in sequence: service failure + business impact (P0), no workaround + deadline (P1), executive/urgent request (P2), default to P3 if none apply.

## Possible Strategies
1. Check for service failure (a) and business impact (b) with no workaround (c) → P0
2. If no P0 conditions, check for no workaround (c) with deadline (d) → P1
3. If no P1 conditions, check for executive sender (e) with urgent request (f) → P1
4. If no P1 conditions, check for deadline (d) alone → P1
5. If no conditions apply, default to P3

## Retrieved Lessons
- **mx-email-priority-evaluation-schema**: Conditions must be evaluated in strict sequence; a, b, c together trigger P0.
- **MX-mx02-h11**: When a, b, c are all true, assign P0 regardless of other factors.
- **MX-mx02-h04**: Deadline alone (d) does not justify P1 unless paired with other urgent factors.
- **MX-mx02-h07**: Sender role (e.g., Project Specialist) may imply executive status if context suggests authority.

## Execution Checklist
1. **Check for P0 conditions**:
   - Is service failure (a) present? ✅ Yes
   - Is business impact (b) present? ✅ Yes
   - Is no workaround (c) present? ✅ Yes
   - If all true → Assign **P0**

2. **If P0 not met**, check for P1 conditions:
   - Is no workaround (c) and deadline (d) present? ✅ Yes (c: true, d: true)
   - If true → Assign **P1**

3. **If P1 not met**, check for P2 conditions:
   - Is executive sender (e) with urgent request (f)? ❌ e: false (Project Specialist), f: false
   - If true → Assign **P2**

4. **If P2 not met**, check for P3:
   - If no conditions apply → Assign **P3**

## Cautions
- Must evaluate conditions strictly in sequence; higher conditions override lower ones.
- Default P3 only applies when all conditions fail.
- Sender role (e) must be explicitly checked against email text (e.g., "executive" or equivalent).
- A deadline (d) alone does not justify P1 unless paired with other urgent factors (a, b, c, or f).

Current observations and environment feedback always override this skill.