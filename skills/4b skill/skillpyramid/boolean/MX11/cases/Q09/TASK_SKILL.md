# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on predefined conditions related to service failure, customer impact, workaround availability, deadlines, executive sender status, and urgent requests.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If a is false, check if the customer's business is affected (b). If true, assign P1.
3. If a and b are false, check if no workaround is available (c). If true, assign P2.
4. If a, b, and c are false, evaluate the default conditions (d, e, f) to assign P3.

## Retrieved Lessons
- **MX-mx11-h06**: Service failure (a) overrides other conditions, leading to P0.
- **MX-mx11-h18**: Service failure (a) and deadline (d) together justify P0.
- **MX-mx11-h02**: No workaround (c) leads to P2 when a and b are false.

## Execution Checklist
1. **Check service failure (a)**: Is the internal processing service failing?  
   - **True**: Assign P0.  
   - **False**: Proceed to check customer impact (b).  
2. **Check customer impact (b)**: Is the customer's business affected?  
   - **True**: Assign P1.  
   - **False**: Proceed to check workaround availability (c).  
3. **Check workaround availability (c)**: Is no workaround available?  
   - **True**: Assign P2.  
   - **False**: Proceed to default conditions.  
4. **Default conditions (d, e, f)**:  
   - **Deadline (d)**: Is there a stated deadline?  
   - **Executive (e)**: Is the sender an executive?  
   - **Urgent request (f)**: Is there an explicit request for urgent action?  
   - **All false**: Assign P3.  

## Cautions
- Conditions are evaluated in strict order (a → b → c).  
- Deadlines (d), executive status (e), and urgent requests (f) only override if a, b, c are false.  
- The email's content must be parsed exactly as provided; do not infer missing facts.  
- The sender's role (e) and urgency (f) are only relevant if a, b, c are false.  

Current observations and environment feedback always override this skill.