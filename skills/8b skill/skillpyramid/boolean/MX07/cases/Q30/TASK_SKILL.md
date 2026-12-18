# Email Priority Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on organizational policies, prioritizing urgent requests, service failures, and business impact.

## Possible Strategies
1. Check for explicit urgent request indicators (fact f) first
2. If not present, evaluate service failure (a) for P0
3. If no service failure, check business impact (b) or no workaround (c) for P1
4. If no impact/workaround, check for stated deadline (d) for P2
5. Default to P3 if none of the above conditions apply

## Retrieved Lessons
- **detect-explicit-urgent-request**: Explicit urgent request wording ("urgent", "immediately", "act now") triggers P0
- **mx-mx07-h09**: Explicit urgent requests (f) always override other conditions
- **mx07-h05-priority**: Sender status (e) and deadlines (d) are evaluated only when f is false
- **priority-evaluator**: Service failures (a) and urgent requests (f) take priority over other factors

## Execution Checklist
1. **Check for explicit urgent request (f)**:
   - Look for phrases like "urgent", "immediately", "act now", or "please act immediately"
   - The sender explicitly requested urgent action: ✅ **True** ("This is urgent. Please act immediately")

2. **Evaluate service failure (a)**:
   - The email reports a service failure: ✅ **True** ("internal processing service has failed")

3. **Check business impact (b) and no workaround (c)**:
   - Customer's work is blocked: ✅ **True** ("customer has confirmed that their work is blocked")
   - No workaround available: ✅ **True** ("There is currently no workaround available for this request")

4. **Check for stated deadline (d)**:
   - Deadline specified: ✅ **True** ("delivery must be completed by 09:00 on November 10")

5. **Check sender status (e)**:
   - Sender is an executive: ✅ **True** ("Chief Operating Officer")

## Cautions
- Explicit urgent request (f) always overrides other conditions
- Service failure (a) and business impact (b) are secondary checks when f is false
- Deadline (d) only affects priority when f is false
- Executive sender (e) doesn't directly affect priority but may influence urgency perception

Current observations and environment feedback always override this skill.