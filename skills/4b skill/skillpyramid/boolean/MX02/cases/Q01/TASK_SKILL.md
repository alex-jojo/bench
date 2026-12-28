# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, deadlines, and sender role, following the organization's policy.

## Possible Strategies
1. Check if the email reports a service failure (a).  
2. If not, check if the email states a deadline (d).  
3. If not, check if the sender is an executive (e).  
4. If none of the above, default to P3.  

## Retrieved Lessons
- **Deadline (d)** takes precedence over other factors. A stated deadline (e.g., "delivery by 09:00 on November 10") triggers **P0**.  
- **Sender role (e)** is relevant but only if no higher-priority conditions (a, d) are met.  
- **Urgent requests (f)** are not part of the three conditions (a, d, e) but may influence the default.  
- **No workaround (c)** or **customer impact (b)** are not applicable here.  

## Execution Checklist
- **Check for service failure (a):** The email confirms the internal processing service is running normally → **a = false**.  
- **Check for deadline (d):** The email states "delivery must be completed by 09:00 on November 10" → **d = true**.  
- **Check for sender role (e):** The sender is a Chief Operating Officer → **e = true**.  
- **Apply priority rules:** Since **d** is true, the priority is **P0**.  

## Cautions
- Conditions must be evaluated in order (a → d → e). Deadlines override other factors unless explicitly negated.  
- The sender's executive role (e) does not override a stated deadline (d) in this framework.  
- If no deadline is stated but the customer’s work is blocked, **d** may still apply.  
- Always prioritize the first true condition (a, d, e) over the default.  

Current observations and environment feedback always override this skill.