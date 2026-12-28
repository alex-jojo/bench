# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on organizational criteria, evaluating six facts in a strict order of precedence.

## Possible Strategies
1. Check for service failure (a). If true, assign P0.
2. Check if customer's business is affected (b). If true, assign P1.
3. Check if no workaround is available (c). If true, assign P2.
4. Check for a stated deadline (d). If true, assign P3.
5. Check if sender is an executive (e). If true, assign P0.
6. Check if urgent action is explicitly requested (f). If true, assign P0.

## Retrieved Lessons
- **MX-mx05-h16**: Customer impact (b) overrides other factors when true. If a service failure (a) is false but customer impact (b) is true, assign P1.
- **MX-mx05-h06**: No workaround (c) directly maps to P2. If c is false, prioritize other conditions.
- **MX-mx05-h14**: Deadline (d) and executive (e) are secondary to service failure (a) or customer impact (b).
- **MX-mx05-h09**: Urgent requests (f) override service failures (a) if no deadline (d) is set, but require explicit urgency.

## Execution Checklist
1. **Service Failure (a)**: Is the email reporting a service failure?  
   - **False** (Service is running normally).
2. **Customer Impact (b)**: Is the customer's business affected?  
   - **True** (Customer's work is blocked).
3. **No Workaround (c)**: Is a workaround unavailable?  
   - **False** (Workaround is available).
4. **Deadline (d)**: Is a deadline stated?  
   - **False** (No deadline mentioned).
5. **Executive (e)**: Is the sender an executive?  
   - **True** (Chief Operating Officer).
6. **Urgent Request (f)**: Is urgent action explicitly requested?  
   - **False** (Email requests to follow usual schedule).

## Cautions
- **Order Matters**: Conditions must be evaluated in strict sequence (a → b → c → d → e → f). Earlier conditions override later ones.
- **Executive Role (e)**: While e is a strong indicator, it only triggers P0 if no earlier conditions are true.
- **Urgent Request (f)**: Explicit urgency (f) overrides all other factors, but only if no deadline (d) is stated.
- **Customer Impact (b)**: Even without a service failure (a), customer impact (b) directly maps to P1.
- **Default Rule**: If no conditions are true, default to P3. However, this scenario has b true, so P1 is correct.

Current observations and environment feedback always override this skill.