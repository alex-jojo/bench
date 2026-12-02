# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on six conditions: service failure (a), customer impact (b), no workaround (c), deadline (d), executive sender (e), and urgent request (f). The first true condition in the ordered sequence (a → b → c → d → e → f) determines the priority. If none are true, default to P3.

## Possible Strategies
1. **Check for service failure (a)**: If true, prioritize **P0**.
2. **Check for customer impact (b)**: If true, prioritize **P2**.
3. **Check for no workaround (c)**: If true, prioritize **P0**.
4. **Check for deadline (d)**: If true, prioritize **P0**.
5. **Check for executive sender (e)**: If true, prioritize **P0**.
6. **Check for urgent request (f)**: If true, prioritize **P0**.

## Retrieved Lessons
- **MX-mx10-h14**: Service failure (a) and no workaround (c) → P0.
- **MX-mx10-h04**: Service failure (a) → P0.
- **MX-mx10-h13**: Service failure (a) and customer impact (b) → P1.

## Execution Checklist
1. **Service failure (a)**: Does the email report a service failure?  
   - Yes → **P0**.
   - No → Proceed to check **b**.
2. **Customer impact (b)**: Is the customer's business affected?  
   - Yes → **P2**.
   - No → Proceed to check **c**.
3. **No workaround (c)**: Is there no workaround available?  
   - Yes → **P0**.
   - No → Proceed to check **d**.
4. **Deadline (d)**: Is there a stated deadline?  
   - Yes → **P0**.
   - No → Proceed to check **e**.
5. **Executive sender (e)**: Is the sender an executive?  
   - Yes → **P0**.
   - No → Proceed to check **f**.
6. **Urgent request (f)**: Does the sender explicitly ask for urgent action?  
   - Yes → **P0**.
   - No → Default to **P3**.

## Cautions
- **Order matters**: Conditions are evaluated in strict sequence (a → b → c → d → e → f). Earlier conditions override later ones.
- **Avoid conflating factors**: External factors like deadlines (d) or executive status (e) do not override the three primary conditions (a, b, c).
- **Verify explicitness**: Ensure the email explicitly states each fact (e.g., "no workaround" or "urgent request").
- **Default fallback**: If none of the conditions are true, default to **P3**.