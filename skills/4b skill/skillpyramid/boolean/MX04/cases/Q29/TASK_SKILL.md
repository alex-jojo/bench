# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failures, customer impact, workarounds, deadlines, sender role, and urgency requests.

## Possible Strategies
Evaluate the email against six conditions in order of precedence. If none apply, use the default priority (P3). Conditions include service failure (a), customer impact (b), no workaround (c), deadline (d), sender as executive (e), and explicit urgency request (f).

## Retrieved Lessons
- **MX-mx04-h17**: Service failure (a) is true but overridden by no customer impact (b false) and no workaround (c true), with sender asking for usual schedule (f false), leading to default P3.
- **MX-mx04-h12**: No workaround (c) overrides urgency (f) when service failure (a) and customer impact (b) are false, resulting in P2.
- **MX-mx04-h19**: Default (P1) applies when none of the three conditions (a, b, c) are true, even if executive (e) or urgency (f) are present.

## Execution Checklist
1. **Check for service failure (a)**: Is the email reporting a service failure?  
   - This email confirms the service is running normally → **False**.

2. **Check for customer impact (b)**: Is the customer's business affected?  
   - Customer confirms work is unaffected → **False**.

3. **Check for no workaround (c)**: Is there no available workaround?  
   - A workaround is explicitly stated to be available → **False**.

4. **Check for deadline (d)**: Is a deadline explicitly stated?  
   - No agreed delivery date or deadline → **False**.

5. **Check sender role (e)**: Is the sender an executive?  
   - Sender is a Project Specialist → **False**.

6. **Check for urgency (f)**: Does the sender explicitly ask for urgent action?  
   - Sender requests to follow the usual schedule → **False**.

**All conditions are false. Default priority is P3.**

## Cautions
- Conditions must be evaluated in strict order. Default applies only when all conditions are false.
- Avoid assumptions about unmentioned factors (e.g., implied urgency or deadlines).
- The default (P3) is used when no conditions are met, even if other factors (e.g., sender role) might suggest higher priority.