# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, sender role, and urgency according to organizational policy.

## Possible Strategies
1. Evaluate conditions in order: service failure (a) → customer impact (b) → deadline (d) → executive sender (e) → urgent request (f)
2. Use first true condition to determine priority
3. Default to P3 if all conditions are false

## Retrieved Lessons
- **Deadline (d)** triggers P1 even if the sender requests usual schedule (MX-mx10-h02)
- **Executive sender (e)** only elevates priority if service failure (a) is confirmed (MX-mx10-h06)
- **No workaround (c)** defaults to P2 but is overridden by explicit service failure (a) (MX-mx10-h03)
- **Service failure (a)** always triggers P0 regardless of other factors (MX-mx10-h04)

## Execution Checklist
1. **Check service failure (a)**: Is the service confirmed as normal?  
   - Email states: "internal processing service is running normally" → **False**

2. **Check customer impact (b)**: Is the customer's work blocked?  
   - Email states: "customer has confirmed their work is proceeding normally" → **False**

3. **Check deadline (d)**: Is there a stated deadline?  
   - Email states: "delivery must be completed by 09:00 on November 10" → **True**  
   → Apply **P1** based on deadline

4. **Check executive sender (e)**: Is the sender an executive?  
   - Sender is "Chief Operating Officer" → **True** (but d already triggered P1)

5. **Check urgent request (f)**: Is urgent action explicitly requested?  
   - Email says "follow the usual schedule" → **False**

## Cautions
- Deadline (d) takes precedence over executive sender (e) in priority evaluation
- Service failure (a) always overrides all other conditions
- "Follow usual schedule" explicitly negates urgent request (f)
- Default to P3 only when all conditions (a, b, c) are false

Current observations and environment feedback always override this skill.