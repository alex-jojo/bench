# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on organizational policy conditions related to service failures, customer impact, workarounds, deadlines, sender role, and explicit urgency requests.

## Possible Strategies
Evaluate the email against conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), and f (explicit urgency). The first true condition determines the priority. If none of a-c are true, apply the default based on d-e-f.

## Retrieved Lessons
- **MX-mx09-h14**: Service failure (a) → P0. 
- **MX-mx09-h10**: No workaround (c) → P2. 
- **MX-mx09-h11**: Sender requests non-urgent schedule (f) → P3. 
- **MX-mx09-h17**: Deadline + urgency (d/f) → P2. 

## Execution Checklist
1. **Check for service failure (a)**: Does the email report a service failure?  
   - This email states the service is running normally → **False**.

2. **Check for customer impact (b)**: Is the customer's business affected?  
   - The customer's work is blocked → **True**, but **c** takes precedence.

3. **Check for no workaround (c)**: Is there no available workaround?  
   - The email explicitly states "no workaround available" → **True**.  
   → **Priority: P2** (per MX-mx09-h10).

4. **Check for deadline (d)**: Is there a stated deadline?  
   - No deadline mentioned → **False**.

5. **Check for executive sender (e)**: Is the sender an executive?  
   - Sender is a Project Specialist → **False**.

6. **Check for explicit urgency (f)**: Does the sender explicitly ask for urgent action?  
   - "This is urgent. Please act immediately" → **True**, but **c** overrides this.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → default). 
- Explicit urgency (f) only overrides deadlines (d) if it directly requests immediate action. 
- If **c** is true, it takes precedence over other conditions (d, e, f). 
- Always verify the email's content against the exact policy conditions. 
Current observations and environment feedback always override this skill.