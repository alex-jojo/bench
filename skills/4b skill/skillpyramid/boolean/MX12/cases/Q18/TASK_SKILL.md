# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
Evaluate the email against six conditions (a, b, c, d, e, f) in order. The first true condition determines the priority. If none are true, default to P3.

## Retrieved Lessons
- **MX-mx12-h18**: Service failure (a) directly maps to P0, overriding customer impact (b) or workaround availability (c).
- **MX-mx12-h06**: Service failure (a) and urgent request (f) together map to P0.
- **MX-mx12-h02**: Deadline (d) overrides other conditions if true, but only when no workaround (c) is available.

## Execution Checklist
1. **Check for service failure (a)**:  
   - The email states the internal processing service has failed. **True** → Priority is **P0**.
2. **Check for customer impact (b)**:  
   - Customer work is blocked. **True**, but **a** takes precedence.
3. **Check for no workaround (c)**:  
   - A workaround is available. **False**.
4. **Check for deadline (d)**:  
   - Delivery must be completed by 09:00 on November 10. **True**, but **a** is evaluated first.
5. **Check for executive sender (e)**:  
   - Sender is a Project Specialist. **False**.
6. **Check for urgent request (f)**:  
   - Sender requests to follow the usual schedule. **False**.

## Cautions
- Always evaluate conditions in strict order (a → b → c → d → e → f).  
- Deadlines (d) and executive status (e) only override if **a** is false.  
- If **a** is true, priority is **P0** regardless of other factors.  
- The sender's role (e) or explicit request (f) do not override **a** or **d** when applicable.  

Current observations and environment feedback always override this skill.