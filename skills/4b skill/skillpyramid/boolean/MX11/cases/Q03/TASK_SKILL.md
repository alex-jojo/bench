# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failures, customer impact, workarounds, deadlines, sender role, and urgent requests.

## Possible Strategies
Evaluate the email against conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), and f (urgent request) in order. The first true condition dictates the priority. If none are true, use the default (d, e, f).

## Retrieved Lessons
- **MX-mx11-h06**: Service failure (a) directly maps to P0.
- **MX-mx11-h09**: Executive role (e) and deadlines (d) may influence default priority if a, b, c are false.
- **MX-mx11-h18**: Deadline (d) and urgent request (f) override service failure (a) in some cases.

## Execution Checklist
1. **Check for service failure (a)**: Is the internal processing service down?  
   - Yes → Assign **P0**.  
   - No → Proceed to next condition.  
2. **Check for customer impact (b)**: Is the customer's business affected?  
   - Yes → Assign **P0**.  
   - No → Proceed to next condition.  
3. **Check for no workaround (c)**: Is there no available workaround?  
   - Yes → Assign **P2**.  
   - No → Proceed to next condition.  
4. **Check for deadline (d)**: Is there a stated deadline?  
   - Yes → Assign **P2** (if a, b, c are false).  
   - No → Proceed to next condition.  
5. **Check for executive sender (e)**: Is the sender an executive?  
   - Yes → Assign **P2** (if a, b, c, d are false).  
   - No → Proceed to next condition.  
6. **Check for urgent request (f)**: Does the sender explicitly ask for immediate action?  
   - Yes → Assign **P0** (if a, b, c, d, e are false).  
   - No → Assign **P3**.

## Cautions
- **Condition order is critical**: a → b → c → d → e → f.  
- **Deadline (d) and urgent request (f)** may override service failure (a) in some scenarios.  
- **Executive role (e)** and **workaround availability (c)** are not part of the three conditions but may influence the default priority.  
- Always prioritize the first true condition in the order listed.  
- Current observations and environment feedback always override this skill.