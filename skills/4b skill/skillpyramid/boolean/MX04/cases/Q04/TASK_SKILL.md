# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, executive sender, and urgency.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If no service failure, check if customer's business is affected (b). If true, assign P1.
3. If neither a nor b is true, check if no workaround is available (c). If true, assign P2.
4. If none of a, b, c are true, evaluate the default conditions (d, e, f) in order: deadline (d), executive sender (e), urgent request (f). If any are true, assign P0, P1, or P2 accordingly. If none, assign P3.

## Retrieved Lessons
- **MX-mx04-h19**: Executive urgency (e) and urgent request (f) do not override service failure (a) or customer impact (b) unless lower-priority conditions are false.
- **MX-mx04-h10**: Service failure (a) and customer impact (b) are strong indicators for P0 and P1, respectively.
- **MX-mx04-h07**: No workaround (c) alone can justify P0 if service failure (a) is false.
- **MX-mx04-h12**: Executive sender (e) and urgent request (f) do not override no workaround (c) in this context.
- **MX-mx04-h02**: Service failure (a) is the highest priority condition, overriding others.
- **MX-mx04-h17**: Default priority (P3) applies when no conditions are met, even if an executive (e) or urgent request (f) is present.

## Execution Checklist
- **Check service failure (a)**: Is the internal processing service reported as failed?  
- **Check customer impact (b)**: Is the customer's business affected?  
- **Check no workaround (c)**: Is a workaround explicitly stated as unavailable?  
- **Check deadline (d)**: Is a deadline explicitly stated?  
- **Check executive sender (e)**: Is the sender an executive?  
- **Check urgent request (f)**: Does the email explicitly ask for immediate action?  

If **a** is true → **P0**  
Else if **b** is true → **P1**  
Else if **c** is true → **P2**  
Else if **d** is true → **P0**  
Else if **e** is true → **P1**  
Else if **f** is true → **P0**  
Else → **P3**

## Cautions
- Always evaluate conditions in strict order (a → b → c → d → e → f).  
- Executive sender (e) and urgent request (f) only override if lower-priority conditions (a, b, c) are false.  
- The presence of a deadline (d) or urgent request (f) does not override service failure (a) or customer impact (b).  
- The default priority (P3) applies only when none of the conditions are met, even if an executive (e) or urgent request (f) is present.  
- The email's content must be explicitly checked for each condition; assumptions are not allowed.