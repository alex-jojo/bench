# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, workaround availability, deadlines, executive sender, and urgent request, incorporating executive urgency override logic.

## Possible Strategies
1. Evaluate the email against the three primary conditions (service failure, customer impact, workaround) in strict order. 
2. If none apply, assess based on the deadline condition. 
3. Incorporate executive sender status and urgent request flags for override logic. 
4. Apply organizational policy rules for priority assignment.

## Retrieved Lessons
- **MX-mx11-h17**: Service failure (a), customer impact (b), workaround (c), deadline (d), executive sender (e), urgent request (f) are evaluated in order. 
- **MX-mx11-h19**: Executive urgency override applies when e and f are true with a, b, c, d false. 
- **MX-mx11-h05-revised**: Executive sender and urgent request override when no other conditions apply. 
- **MX-mx11-h11**: Service failure (a) and deadline (d) take precedence over other conditions. 
- **MX-mx11-h08**: Service failure (a) and customer impact (b) trigger P0 priority. 
- **MX-mx11-h12**: Service failure (a) and deadline (d) override other conditions.

## Execution Checklist
1. **Check service failure (a)**: The email reports a service failure? ✅ Yes (internal processing service failed)
2. **Check customer impact (b)**: Is the customer's business affected? ❌ No (customer work proceeds normally)
3. **Check workaround availability (c)**: Is a workaround available? ❌ No (workaround is available)
4. **Check deadline (d)**: Does the email state a deadline? ✅ Yes (delivery by 09:00 on Nov 10)
5. **Check executive sender (e)**: Is the sender an executive? ✅ Yes (Chief Operating Officer)
6. **Check urgent request (f)**: Does the sender explicitly ask for urgent action? ❌ No (requests to follow usual schedule)

**Priority Assignment**:
- Since **a** (service failure) is true, priority is set to **P0** (highest urgency) per organizational policy. 
- Deadline (d) and executive sender (e) conditions are secondary and do not override the service failure condition. 
- Urgent request (f) is false, so executive urgency override logic does not apply.

## Cautions
- Conditions must be evaluated in strict order: a → b → c → d. 
- Executive urgency override only applies when a, b, c, d are false and e and f are true. 
- Deadline (d) takes precedence over default priority when a, b, c are false. 
- Always verify that the email content matches the boolean flags (a-f) before applying priority rules. 
- Current observations and environment feedback always override this skill.