# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency.

## Possible Strategies
Evaluate the email's content against the six facts (a, b, c, d, e, f) in the order: a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request). The first true condition dictates the priority. If none are true, use the default (P3).

## Retrieved Lessons
- **MX-mx05-h06**: "No workaround available (c)" directly maps to P2.
- **MX-mx05-h14**: Deadline (d) and executive (e) are secondary to no workaround (c).
- **MX-mx05-h19**: Deadline (d) is prioritized over executive (e) and urgent request (f) when true.

## Execution Checklist
1. **Check for service failure (a)**: The email reports a service failure (a = true).  
2. **Check for customer impact (b)**: The customer's work is blocked (b = true).  
3. **Check for no workaround (c)**: No workaround is available (c = true).  
4. **Check for deadline (d)**: Delivery must be completed by 09:00 on November 10 (d = true).  
5. **Check for executive (e)**: Sender is a Chief Operating Officer (e = true).  
6. **Check for urgent request (f)**: Email explicitly requests to follow the usual schedule (f = false).  

**First true condition**: c (no workaround available) → **P2**.

## Cautions
- **Condition order**: Always evaluate a, b, c first. If none are true, check d, e, f.  
- **Deadline (d)**: Even if true, it does not override c (no workaround).  
- **Executive (e)**: Does not override c or d in this case.  
- **Urgent request (f)**: Explicitly negated by the email's request to follow the usual schedule.  

Current observations and environment feedback always override this skill.