# Determine Email Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on the sender's role, content, and urgency indicators.

## Possible Strategies
Evaluate the email against six conditions in order: service failure (a), customer impact (b), no workaround (c), deadline (d), executive sender (e), and urgent request (f). The first true condition dictates the priority. If none are true, use the default.

## Retrieved Lessons
- **MX-mx11-h09**: When a deadline and executive role are present but no service failure, customer impact, or no workaround, the priority is P2.
- **MX-mx11-h02**: If no workaround (c) is true and service failure (a) and customer impact (b) are false, the priority is P2.
- **MX-mx11-h13**: No workaround (c) maps to P1, but if urgent request (f) is also true, it does not override c.
- **MX-mx11-h06**: Service failure (a) maps to P0, overriding other conditions.

## Execution Checklist
1. **Check for service failure (a)**: Is the internal processing service failing?  
   - **True**: Assign **P0** (highest priority).  
   - **False**: Proceed to next condition.

2. **Check for customer impact (b)**: Is the customer's business affected?  
   - **True**: Assign **P1**.  
   - **False**: Proceed to next condition.

3. **Check for no workaround (c)**: Is there no available workaround?  
   - **True**: Assign **P2**.  
   - **False**: Proceed to next condition.

4. **Check for deadline (d)**: Is there a stated deadline?  
   - **True**: Assign **P3** (default if no other condition is true).  
   - **False**: Proceed to next condition.

5. **Check for executive sender (e)**: Is the sender an executive?  
   - **True**: Assign **P3** (default if no other condition is true).  
   - **False**: Proceed to next condition.

6. **Check for urgent request (f)**: Does the sender explicitly ask for urgent action?  
   - **True**: Assign **P0** (highest priority).  
   - **False**: Use default (P3).

## Cautions
- Ensure conditions are evaluated in order. Executive role (e) and urgent request (f) only override if all higher-priority conditions (a-c) are false.
- The presence of a deadline (d) or executive (e) does not override a true service failure (a) or no workaround (c).
- If multiple conditions are true, the first one in the order (a → b → c → d → e → f) determines the priority.