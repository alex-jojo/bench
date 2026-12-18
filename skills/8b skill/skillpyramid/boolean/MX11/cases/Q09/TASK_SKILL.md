# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0, P1, P2, P3) based on service failure, customer impact, deadlines, and executive urgency.

## Possible Strategies
Evaluate conditions in this order:
1. **Service Failure + Customer Impact (a AND b)** → P0
2. **Deadline (d) or Executive Sender (e) or Urgent Request (f)** → P1/P2
3. **Default** → P3

## Retrieved Lessons
- **mx-email-priority-check**: Prioritizes service failure (a) and customer impact (b) over deadlines (d) and urgency (f).
- **priority-assessment**: Deadlines (d) and executive urgency (e/f) trigger P1/P2 if higher-priority conditions fail.
- **mx-priority-check**: Executive senders (e) and urgent requests (f) elevate priority to P2.

## Execution Checklist
1. **Check Service Failure (a)**: "internal processing service has failed" → ✅ True  
2. **Check Customer Impact (b)**: "customer's work is blocked" → ✅ True  
3. **Check Workaround (c)**: "workaround is available" → ❌ False  
4. **Check Deadline (d)**: "delivery by 09:00 on November 10" → ✅ True  
5. **Check Executive Sender (e)**: "Chief Operating Officer" → ✅ True  
6. **Check Urgent Request (f)**: "follow usual schedule" → ❌ False  

**Priority Decision**:  
- **Condition 1 (a AND b)** is true → **Assign P0**  
- **Conditions 2-3** are irrelevant due to condition 1 being true  

## Cautions
- **P0 overrides all other conditions** when service failure (a) and customer impact (b) are both true.  
- **Executive urgency (e/f)** only applies if higher-priority conditions (a/b) are false.  
- **Deadline (d)** is secondary to service failure (a) and customer impact (b).  

Current observations and environment feedback always override this skill.