# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0-P3) to emails based on specific conditions related to service failure, customer impact, workaround, deadline, executive sender, and urgent request, including delegation to executive urgency override logic.

## Possible Strategies
Evaluate the email against the following conditions in order: 
1. Service failure (a)
2. Customer's business is affected (b)
3. No workaround available (c)
4. Deadline (d)
If none of these conditions are met, default to P3. 

## Retrieved Lessons
- **MX-mx11-h17**: Checks for service failure, customer impact, deadline, and executive sender.
- **MX-mx11-h19**: Uses deadline, executive sender, urgent request, and customer impact for priority.
- **mx-mx11-h05-revised**: Overrides priority when executive sender and urgent request are true with no other conditions.
- **executive-urgent-priority-override**: Sets priority to P2 when executive sender and urgent request are true with no other conditions.
- **MX-mx11-h08**: Evaluates service failure, customer impact, workaround, deadline, and executive urgency.

## Execution Checklist
1. **Check for service failure (a)**: The email states the internal processing service is running normally → **false**.
2. **Check for customer impact (b)**: The customer's work is blocked and cannot proceed → **true**.
3. **Check for no workaround (c)**: "There is currently no workaround available for this request" → **true**.
4. **Check for deadline (d)**: "Delivery must be completed by 09:00 on November 10" → **true**.
5. **Check for executive sender (e)**: Sender is a Project Specialist → **false**.
6. **Check for urgent request (f)**: "This is urgent. Please act immediately" → **true**.

**Priority Assignment**:
- Since **b** (customer impact) is true, the priority is **P0**.
- Even though **c** (no workaround) and **d** (deadline) are true, the first true condition in the sequence (a → b → c → d) determines the priority.

## Cautions
- Conditions are evaluated in strict order. 
- Executive sender (e) and urgent request (f) only override if no other conditions apply.
- Ensure the email's content is correctly interpreted to avoid misclassifying conditions.
- If the email includes both a deadline and urgent request, the first true condition in the sequence takes precedence.