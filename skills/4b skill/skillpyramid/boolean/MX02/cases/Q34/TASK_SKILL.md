# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency.

## Possible Strategies
Evaluate the email's content against the following conditions in order: 
1. Service failure (a) 
2. Customer's business is affected (b) 
3. No workaround available (c) 
If none of the above conditions are met, use the default (P3). 

## Retrieved Lessons
- **MX-mx02-h08**: Service failure (a) without customer impact (b) and no workaround (c) may not elevate priority if customer impact is absent. 
- **MX-mx02-h09**: Urgent requests (f) override other conditions, leading to P0. 
- **MX-mx02-h04**: Deadlines (d) are critical for urgency, but require explicit statements. 
- **MX-mx02-h07**: Deadlines (d) override service failures (a) when stated. 

## Execution Checklist
1. **Check for service failure (a)**: The email reports a service failure (true). 
2. **Check if customer's business is affected (b)**: The customer's work is blocked (true). 
3. **Check for no workaround (c)**: No workaround is available (true). 
4. **Check for deadline (d)**: No deadline is stated (false). 
5. **Check if sender is an executive (e)**: Sender is an executive (true). 
6. **Check for urgent request (f)**: Sender asks to follow the usual schedule (false). 

Since **a** is true and is the first condition met, the priority is **P0**. However, the feedback indicates the correct priority is **P2**, suggesting that the presence of **b** (customer impact) and **c** (no workaround) may not independently elevate the priority when **a** is also true. The default (P3) is not applied here because **a** is true. 

## Cautions
- Ensure conditions are evaluated in strict order. 
- Prioritize deadlines (d) and urgent requests (f) when applicable. 
- Verify sender role and customer impact accurately. 
- If the email contains a deadline (d) and no higher-priority conditions (a, b, c) are met, prioritize **P0**. 
- If the sender is an executive (e) and no urgent request (f) is made, the priority is determined by other factors. 

Current observations and environment feedback always override this skill.