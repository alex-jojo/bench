# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of service failure, business impact, deadlines, and sender urgency.

## Possible Strategies
1. Check for service failure + business impact (P0)
2. Verify no workaround + deadline (P1)
3. Confirm executive sender or explicit urgency request (P2)
4. Default to P3 if none apply

## Retrieved Lessons
- **priority-evaluation-framework**: Conditions must be evaluated in strict order: P0 > P1 > P2 > P3
- **MX-mx03-h12**: Executive sender + urgent request overrides other factors for P0
- **MX-mx03-h02**: Service failure + business impact + no workaround + urgency request = P1 if no deadline

## Execution Checklist
1. **Check Condition 1 (P0)**: 
   - Does the email report a service failure (a) AND business impact (b)?
   - In this case: ✅ a = true (service failure), ✅ b = true (business blocked)
   - Assign **P0** immediately if both are true

2. **Check Condition 2 (P1)**: 
   - If Condition 1 is false, check for no workaround (c) AND deadline (d)
   - In this case: Condition 1 is true, so skip

3. **Check Condition 3 (P2)**: 
   - If Conditions 1-2 are false, check for executive sender (e) OR explicit urgency (f)
   - In this case: Condition 1 is true, so skip

4. **Default (P3)**: 
   - Only if all conditions are false

## Cautions
- Strictly follow evaluation order: P0 conditions override all lower priorities
- A deadline (d) alone does not trigger P1 without no workaround (c)
- Executive sender (e) or urgency request (f) alone only triggers P2 if higher conditions fail
- Service failure + business impact (a+b) always triggers P0 regardless of other factors

Current observations and environment feedback always override this skill.