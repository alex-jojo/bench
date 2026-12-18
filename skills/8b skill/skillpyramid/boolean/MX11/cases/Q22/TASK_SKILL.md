# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0, P1, P2, P3) based on email content using a structured decision framework that prioritizes executive urgency, deadlines, customer impact, and service failures.

## Possible Strategies
1. **Check for executive urgency**: If the sender is an executive (e) or explicitly requests urgent action (f), prioritize as P2.
2. **Evaluate deadlines**: If a deadline (d) exists and no higher-priority conditions are met, assign P1.
3. **Assess service impact**: If service failure (a) and customer impact (b) are both true, assign P0.
4. **Default to P3**: If none of the above conditions apply, default to P3.

## Retrieved Lessons
- **Executive urgency (e/f)**: Prioritize as P2 when the sender is an executive or explicitly requests urgent action. This overrides other conditions.
- **Deadline (d)**: Assign P1 if a deadline exists and no higher-priority conditions (e/f, a/b) are met.
- **Customer impact (b) and no workaround (c)**: These factors trigger P0 only if executive urgency or deadlines are absent.
- **Service failure (a)**: Overrides other conditions for P0 when combined with customer impact (b).

## Execution Checklist
1. **Identify sender role**: Confirm if the sender is an executive (e).  
   - In this case, the sender is the Chief Operating Officer (e = true).  
2. **Check for urgent request (f)**: Verify if the email explicitly asks for urgent action.  
   - The email states "Please follow up on the usual schedule," which negates f (false).  
3. **Apply executive urgency rule**: Since e = true, assign **P2** immediately.  
   - This overrides other conditions (b, c, d) due to the strict condition order.  
4. **Verify no higher-priority conditions**: Ensure no service failure (a) or customer impact (b) are present to override P2.  
   - a = false (service is normal), b = true (customer work is blocked). However, e = true takes precedence.  
5. **Finalize priority**: Assign **P2** based on executive sender (e).  

## Cautions
- **Condition order is critical**: Executive urgency (e/f) must be evaluated first, even if other conditions (b, d) are true.  
- **Deadline (d) does not override e/f**: The November 10 deadline (d = true) is secondary to the executive sender (e = true).  
- **Customer impact (b) and no workaround (c)**: These factors only trigger P0 if e/f are false.  
- **Service failure (a)**: Overrides other conditions for P0 only when combined with b.  

Current observations and environment feedback always override this skill.