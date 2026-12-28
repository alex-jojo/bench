# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on predefined conditions related to service failure, customer impact, workaround availability, deadlines, executive sender, and urgent requests.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If a is false, check if the customer's business is affected (b). If true, assign P1.
3. If b is false, check if no workaround is available (c). If true, assign P2.
4. If none of a, b, c are true, evaluate deadlines (d), executive sender (e), and urgent requests (f). Assign P3 if none of these are true.

## Retrieved Lessons
- **MX-mx04-h19**: Conditions are evaluated in strict order (a → b → c). If none are true, default to d/e/f. Executive status (e) and deadlines (d) only override if a, b, c are false.
- **MX-mx04-h10**: Executive sender (e) and customer impact (b) are critical factors. However, the absence of a stated deadline (d) or urgent request (f) may lower the priority.
- **MX-mx04-h17**: Deadlines (d) are critical but only if explicitly stated. A sender's request to follow the usual schedule (f false) negates urgency.
- **MX-mx04-h07**: No workaround (c) can independently justify P0 if a and b are false.

## Execution Checklist
1. **Check for service failure (a)**: Is the email reporting a service failure?  
   - This email states the service is running normally → **False**.
2. **Check for customer impact (b)**: Is the customer's business affected?  
   - The customer's work is blocked → **True**. Assign **P1**.
3. **Check for deadline (d)**: Is there an explicit deadline?  
   - Delivery must be completed by 09:00 on November 10 → **True**, but this is secondary to b being true.
4. **Check for executive sender (e)**: Is the sender an executive?  
   - Yes (Chief Operating Officer) → **True**, but not overriding b.
5. **Check for urgent request (f)**: Does the sender explicitly ask for urgent action?  
   - "Please follow up on the usual schedule" → **False**.

## Cautions
- **Condition order matters**: a → b → c → d/e/f. Do not skip steps.
- **Executive status (e) and deadlines (d)** only override if a, b, c are false.
- **Customer impact (b)** is a strong indicator for P1, even if a deadline (d) is present.
- **Urgent requests (f)** are only relevant if a, b, c are false.