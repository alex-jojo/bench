# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on conditions related to service failures, customer impact, workarounds, deadlines, sender role, and urgency.

## Possible Strategies
Evaluate the email against conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), and f (urgent request) in sequence. The first true condition determines the priority. If none apply, default to P3.

## Retrieved Lessons
- **MX-mx10-h03**: If the customer's business is affected (b) and no workaround is available (c), prioritize P2. However, if a workaround is available (c is false), b alone determines P2.
- **MX-mx10-h14**: If no workaround is available (c), prioritize P0 regardless of other factors.
- **MX-mx10-h10**: Executive status (e) and urgent requests (f) do not override the first true condition (a, b, or c).
- **MX-mx10-h04**: Service failures (a) take precedence over deadlines (d) and executive status (e).

## Execution Checklist
1. **Check condition a (service failure)**: Is the email reporting a service failure?  
   - If true → Assign **P0**.
   - If false → Proceed to next condition.

2. **Check condition b (customer's business affected)**: Is the customer's work blocked or impacted?  
   - If true → Assign **P2**.
   - If false → Proceed to next condition.

3. **Check condition c (no workaround available)**: Is there no available workaround?  
   - If true → Assign **P0**.
   - If false → Proceed to next condition.

4. **Check condition d (deadline)**: Is there a stated deadline?  
   - If true → Does not override earlier conditions (a, b, or c).

5. **Check condition e (executive sender)**: Is the sender an executive?  
   - If true → Does not override earlier conditions (a, b, or c).

6. **Check condition f (urgent request)**: Does the sender explicitly ask for urgent action?  
   - If true → Does not override earlier conditions (a, b, or c).

If none of a, b, or c are true → Assign **P3**.

## Cautions
- Conditions are evaluated in strict order: a → b → c. Lower-priority conditions (d, e, f) do not override higher-priority conditions (a, b, c).
- If a workaround is available (c is false) but the customer's business is affected (b is true), prioritize **P2**.
- Executive status (e) and urgent requests (f) only influence if lower-priority conditions (a-c) are false.
- Always prioritize **P0** if a service failure (a) or no workaround (c) is explicitly stated, even if deadlines (d) or executive status (e) are present.