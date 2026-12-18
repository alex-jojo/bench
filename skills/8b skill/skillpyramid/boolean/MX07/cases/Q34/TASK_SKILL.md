# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on organizational policies, focusing on urgent requests, service failures, and executive involvement.

## Possible Strategies
1. Check for explicit urgent request (f), deadline (d), or executive sender (e) first
2. If any of these conditions are met, assign priority based on the first true condition
3. If not, evaluate service failure (a), business impact (b), or no workaround (c)
4. Default to P3 if no conditions apply

## Retrieved Lessons
- **detect-explicit-urgent-request**: Identifies urgent request keywords (e.g., "urgent", "immediately") for P0
- **mx-mx07-h09**: Executive senders (e) trigger P0 regardless of other factors
- **priority-evaluator**: Service failures (a) and business impact (b) trigger P1 if no higher priority conditions

## Execution Checklist
1. **Check executive sender (e)**: 
   - Is the sender an executive? (Yue Lin is Chief Operating Officer)
   - If yes → Assign **P0** immediately

2. **Check for explicit urgent request (f)**: 
   - Does the email contain "urgent", "immediately", or "act now"? 
   - If yes → Assign **P0**

3. **Check for deadline (d)**: 
   - Is there a stated deadline? 
   - If yes → Assign **P2**

4. **Check service failure (a)**: 
   - Does the email report a service failure? 
   - If yes → Assign **P0**

5. **Check business impact (b)**: 
   - Is the customer's business affected? 
   - If yes → Assign **P1**

6. **Check no workaround (c)**: 
   - Is there no workaround available? 
   - If yes → Assign **P2**

7. **Default**: 
   - If none of the above → Assign **P3**

## Cautions
- Executive sender (e) always triggers P0 regardless of other factors
- "Follow usual schedule" in email body does not negate executive sender (e) priority
- Service failures (a) and business impact (b) only trigger P1 if no higher priority conditions
- No explicit urgent request (f) even if sender is executive

Current observations and environment feedback always override this skill.