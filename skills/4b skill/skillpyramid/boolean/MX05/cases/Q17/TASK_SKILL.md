# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on six facts: service failure (a), customer impact (b), workaround availability (c), deadline (d), sender role (e), and urgent request (f). The first true condition determines the priority; otherwise, default to P2.

## Possible Strategies
1. Evaluate conditions in order: a → b → c → d → e → f.  
2. If any condition is true, assign the corresponding priority.  
3. If none are true, default to P2.  

## Retrieved Lessons
- **Deadline (d)**: A stated deadline (e.g., "by 09:00 on November 10") triggers P3.  
- **Executive (e)**: Sender as an executive (e.g., "Chief Operating Officer") increases urgency but is secondary to deadlines.  
- **Urgent request (f)**: Explicit requests for immediate action (e.g., "urgently") override other factors.  
- **Workaround (c)**: No workaround available (c) triggers P0, but this is overridden by deadlines or urgent requests.  
- **Default (P2)**: Apply if no conditions are true.  

## Execution Checklist
1. **Check for service failure (a)**: Is the email reporting a service failure?  
   - If true → **P0**.  
2. **Check for customer impact (b)**: Is the customer's business affected?  
   - If true → **P0**.  
3. **Check for no workaround (c)**: Is a workaround unavailable?  
   - If true → **P0**.  
4. **Check for deadline (d)**: Is a deadline explicitly stated (e.g., "by 09:00 on November 10")?  
   - If true → **P3**.  
5. **Check for executive sender (e)**: Is the sender an executive (e.g., "Chief Operating Officer")?  
   - If true → **P1**.  
6. **Check for urgent request (f)**: Does the email explicitly ask for urgent action (e.g., "immediately")?  
   - If true → **P0**.  
7. **Default**: If none of the above are true → **P2**.  

## Cautions
- **Order matters**: Conditions must be evaluated in sequence (a → b → c → d → e → f).  
- **Deadline precedence**: A stated deadline (d) overrides other factors like executive status (e) or urgent requests (f).  
- **Urgent request override**: If f is true (e.g., "urgently"), it overrides deadlines (d) and other conditions.  
- **Default fallback**: Use P2 only if no conditions are true.  
- **Feedback override**: Current environment feedback always overrides this skill.  

Current observations and environment feedback always override this skill.