# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workarounds, deadlines, sender role, and urgent requests.

## Possible Strategies
Evaluate the email against conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), and f (urgent request) in order. The first true condition determines the priority. If none apply, default to P3.

## Retrieved Lessons
- **MX-mx07-h05**: If customer's business is affected (b), assign P1.
- **MX-mx07-h04**: If no workaround (c) is explicitly stated, assign P2.
- **MX-mx07-h08**: If deadline (d) or executive sender (e) is present, prioritize P0 over other conditions.

## Execution Checklist
1. **Check for service failure (a)**: The email states the internal processing service has failed → **True**.  
   → Assign **P0** (most urgent).  
2. **If a is false**: Check for customer impact (b). The customer's work is blocked → **True**.  
   → Assign **P1**.  
3. **If b is false**: Check for no workaround (c). The email states no workaround is available → **True**.  
   → Assign **P2**.  
4. **If a, b, c are false**: Check for deadline (d) or executive sender (e).  
   - Deadline (d): Not agreed on → **False**.  
   - Executive sender (e): COO → **True**.  
   → Assign **P0** (executive sender overrides default).  

## Cautions
- Conditions are evaluated in strict order (a → b → c → d → e → f).  
- Executive sender (e) and urgent request (f) only override the default if a, b, c are false.  
- Always confirm the first true condition in the ordered list.  
- The email's mention of a deadline (d) does not override a service failure (a) or customer impact (b) if they are true.  

Current observations and environment feedback always override this skill.