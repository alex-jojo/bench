# EMAIL_PRIORITY_CLASSIFIER

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on six conditions evaluating service failure, customer impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If a is false, check if the customer's business is affected (b). If true, assign P1.
3. If b is false, check if no workaround is available (c). If true, assign P0.
4. If c is false, check if a deadline is mentioned (d). If true, assign P2.
5. If d is false, check if the sender is an executive (e). If true, assign P0.
6. If e is false, check if an urgent request is made (f). If true, assign P0.
7. If none of the above apply, assign P3.

## Retrieved Lessons
- **MX-mx06-h19**: No workaround (c) directly maps to P0. 
- **MX-mx06-h20**: Service failure (a) overrides other factors, assigning P0.
- **MX-mx06-h10**: Deadline (d) and urgent request (f) together trigger P0.
- **MX-mx06-h04**: Deadline (d) and urgent request (f) override other factors, but P0 is correct when both are true.
- **MX-mx06-h06**: Executive sender (e) and service failure (a) together trigger P0.

## Execution Checklist
- **Check condition a (service failure)**: Is the email reporting a service failure? 
- **Check condition b (customer affected)**: Is the customer's business affected? 
- **Check condition c (no workaround)**: Is no workaround available? 
- **Check condition d (deadline)**: Is a deadline mentioned? 
- **Check condition e (executive)**: Is the sender an executive? 
- **Check condition f (urgent request)**: Is there an explicit urgent request? 
- **Default**: If none of the above apply, assign P3.

## Cautions
- Conditions must be evaluated in strict order. 
- Deadlines (d) and urgent requests (f) override other factors when both are true. 
- The default priority (P3) applies only when no conditions are met. 
- Ensure the email is fully parsed for all six conditions before classification.