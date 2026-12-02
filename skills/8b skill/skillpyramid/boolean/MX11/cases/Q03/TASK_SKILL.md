# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on predefined conditions related to service failure, business impact, workaround availability, deadlines, executive senders, and urgent requests.

## Possible Strategies
1. **Check for highest priority conditions first**:
   - **P0**: Service failure (a) **and** business impact (b) **or** no workaround (c)
   - **P1**: Deadline (d) **and** executive sender (e) **or** urgent request (f)
   - **P2**: Executive sender (e) **or** urgent request (f)
   - **P3**: Default if all conditions are false

2. **Evaluate conditions in strict order**:
   - If any condition is true, assign the corresponding priority and stop further checks.

3. **Use email content to extract facts**:
   - Identify service failure, business impact, workaround, deadline, sender role, and urgent request explicitly stated in the email.

## Retrieved Lessons
- **email-priority-evaluator**: Prioritizes service failures and business impacts over deadlines and executives. Conditions must be evaluated in strict order (P0 > P1 > P2 > P3). Deadline and urgent request conditions are secondary unless higher-priority conditions are false.

## Execution Checklist
- **Check Condition 1**: Is (service failure AND business impact) OR no workaround?  
  - Email states: "internal processing service has failed" (a = true), "customer's work is unaffected" (b = false), "workaround is available" (c = false).  
  - **Result**: (true AND false) OR false = false → Condition 1 false.

- **Check Condition 2**: Is (deadline AND executive sender) OR urgent request?  
  - Email states: "delivery must be completed by 09:00 on November 10" (d = true), "sender is Chief Operating Officer" (e = true), "follow usual schedule" (f = false).  
  - **Result**: (true AND true) OR false = true → Condition 2 true. Assign **P1**.

- **Default**: If all conditions are false, assign P3.  
  - **Not applicable** since Condition 2 is true.

## Cautions
- Assumes the email contains all necessary information. If critical details are missing, re-evaluate with additional context.
- "Follow usual schedule" explicitly negates urgent request (f = false).
- Deadline (d) and executive sender (e) independently trigger P1 even without urgent request.

Current observations and environment feedback always override this skill.