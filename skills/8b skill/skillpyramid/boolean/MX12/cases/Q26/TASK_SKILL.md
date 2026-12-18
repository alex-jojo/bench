# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority by first checking if service failure with customer impact or no workaround exists (triggering P0), then assessing deadlines and urgent requests.

## Possible Strategies
1. Check if (service failure AND customer impact) OR no workaround exists → assign P0
2. If not, check for deadline or urgent request → assign P1
3. Default to P3 if no conditions apply

## Retrieved Lessons
- **mx-mx12-h01**: Use (a AND b) OR c for P0 determination
- **evaluate-condition-1**: Base P0 on service failure with customer impact or no workaround
- **mx-mx12-h07**: Evaluate executive sender (e) or urgent request (f) for P1 when P0 conditions are not met

## Execution Checklist
1. **Check for P0 conditions**:
   - Is there a service failure (a)? ❌
   - Is the customer's business affected (b)? ❌
   - Is there no workaround available (c)? ❌
   → None of the P0 conditions are met

2. **Check for P1 conditions**:
   - Is there a stated deadline (d)? ❌
   - Is the sender an executive (e)? ❌
   - Is there an explicit urgent request (f)? ✅
   → Urgent request (f) is true → Assign **P1**

## Cautions
- Assumes email content accurately reflects service status and urgency
- May need manual verification for ambiguous cases where urgency is implied but not explicitly stated
- Prioritizes explicit urgent requests (f) over deadlines (d) when both are present

Current observations and environment feedback always override this skill.