# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If a is false, check if customer's business is affected (b). If true, assign P1.
3. If b is false, check if no workaround is available (c). If true, assign P2.
4. If none of a-c are true, use the default (P3).
5. Evaluate executive sender (e) and urgency (f) as additional factors only if a-c are false.

## Retrieved Lessons
- **MX-mx04-h19**: Urgency (f) and executive role (e) do not override a-c conditions. P1 is default when a-c are false.
- **MX-mx04-h10**: Customer impact (b) overrides urgency (f) when a is false.
- **MX-mx04-h07**: No workaround (c) alone triggers P0 if a-b are false.
- **MX-mx04-h12**: Executive role (e) and urgency (f) do not override c unless a-b are false.
- **MX-mx04-h02**: Service failure (a) always takes precedence over other conditions.
- **MX-mx04-h17**: Service failure (a) is overridden by customer impact (b) and deadline (d) when applicable.

## Execution Checklist
1. **Check service failure (a)**: Is the internal processing service reported as failing?  
   - This email: **False** (service is running normally).

2. **Check customer impact (b)**: Is the customer's business blocked or affected?  
   - This email: **True** (customer work is blocked).

3. **Check no workaround (c)**: Is a workaround explicitly stated as unavailable?  
   - This email: **False** (workaround is available).

4. **Check deadline (d)**: Is a deadline explicitly stated?  
   - This email: **False** (no agreed date).

5. **Check sender role (e)**: Is the sender an executive?  
   - This email: **False** (Project Specialist).

6. **Check urgency (f)**: Does the sender explicitly request immediate action?  
   - This email: **True** ("This is urgent... act immediately").

## Cautions
- Conditions must be evaluated in strict order: a > b > c.  
- Executive role (e) and urgency (f) only override if a-c are false.  
- Urgency (f) does not override customer impact (b) when b is true.  
- The default (P3) applies only when a-c are all false.  
- Current observations and environment feedback always override this skill.