# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the urgency of an email based on service failures, customer impact, workarounds, deadlines, sender role, and explicit urgency requests.

## Possible Strategies
Evaluate the email against conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), and f (urgent request) in order of priority. The first true condition determines the priority level.

## Retrieved Lessons
- **MX-mx10-h14**: If a service failure is reported (a) and no workaround is available (c), prioritize P0.
- **MX-mx10-h13**: If a service failure (a) and customer impact (b) are true but no workaround (c) is available, prioritize P1.
- **MX-mx10-h20**: If no workaround (c) is true, prioritize P0. Deadlines (d) and urgent requests (f) are secondary.
- **MX-mx10-h10**: Service failure (a) and deadline (d) together prioritize P0. Executive status (e) and urgency (f) do not override this.

## Execution Checklist
1. **Check for service failure (a)**: Does the email report a service failure?  
   - Yes: Assign **P0**.  
   - No: Proceed to check **b**.

2. **Check for customer impact (b)**: Is the customer's business affected?  
   - Yes: Assign **P1**.  
   - No: Proceed to check **c**.

3. **Check for no workaround (c)**: Is there no available workaround?  
   - Yes: Assign **P2**.  
   - No: Default to **P3** if no other conditions are true.

4. **Check for deadline (d)**: Is there a stated deadline?  
   - Yes: This may elevate priority but does not override conditions a, b, or c.

5. **Check for executive sender (e)**: Is the sender an executive?  
   - Yes: This may elevate priority but does not override conditions a, b, or c.

6. **Check for urgent request (f)**: Does the sender explicitly ask for urgent action?  
   - Yes: This may elevate priority but does not override conditions a, b, or c.

## Cautions
- Conditions are evaluated in strict order: a > b > c. Deadlines (d), executive status (e), and urgent requests (f) do not override the three primary conditions (a, b, c).
- If a service failure (a) is true, prioritize **P0** regardless of other factors.
- If no service failure (a), customer impact (b), or no workaround (c) is true, default to **P3**.
- Ambiguities in the email (e.g., conflicting facts) require prioritizing the first true condition in the ordered sequence.