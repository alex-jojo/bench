# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency.

## Possible Strategies
Evaluate the email's content against the following conditions in order:
1. **Service Failure (a)**: If the email reports a service failure, prioritize **P0**.
2. **Customer Impact (b) or No Workaround (c)**: If the customer's business is affected or no workaround is available, prioritize **P1**.
3. **Deadline (d), Executive (e), or Urgent Request (f)**: If a deadline, executive involvement, or urgent request is present, prioritize **P0**.
4. **Default**: If none of the above conditions apply, default to **P3**.

## Retrieved Lessons
- **MX-mx03-h04**: No workaround (c) → P1 when service failure (a) is false and customer is unaffected (b).
- **MX-mx03-h01**: Executive role (e) → P1 when no other high-priority conditions are met.
- **MX-mx03-h15**: Service failure (a) with no workaround (c) → P1 if no explicit urgency (f) is requested.

## Execution Checklist
1. **Check for Service Failure (a)**: Does the email report a service failure?  
   - Yes → Assign **P0**.
   - No → Proceed to next condition.
2. **Check for Customer Impact (b) or No Workaround (c)**:  
   - If customer is affected (b) → Assign **P1**.  
   - If no workaround available (c) → Assign **P1**.  
   - No → Proceed to next condition.
3. **Check for Deadline (d), Executive (e), or Urgent Request (f)**:  
   - If deadline (d) or executive (e) is present → Assign **P0**.  
   - If urgent request (f) is explicitly stated → Assign **P0**.  
   - No → Default to **P3**.

## Cautions
- **Order Matters**: Conditions must be evaluated in strict sequence. Service failure (a) takes precedence over other factors.
- **Urgency Overrides**: Even if a service failure is reported (a), the absence of an explicit urgency request (f) or deadline (d) may lower the priority.
- **Workaround Availability**: The presence of a workaround (c) can override service failure (a) if no urgency is requested (f).
- **Executive Role**: An executive (e) may influence priority, but only if no other conditions are met.

Current observations and environment feedback always override this skill.