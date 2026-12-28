# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on organizational policies, evaluating six conditions in order of precedence.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If a is false, check if customer business is affected (b). If true, assign P1.
3. If b is false, check if no workaround is available (c). If true, assign P1.
4. If c is false, check for a stated deadline (d). If true, assign P0.
5. If d is false, check if sender is an executive (e). If true, assign P0.
6. If e is false, check for explicit urgent request (f). If true, assign P0.
7. If none apply, default to P3.

## Retrieved Lessons
- **MX-mx12-h11**: Prioritize no-workaround (c) over executive status (e) or deadlines (d). If c is true, assign P1.
- **MX-mx12-h02**: Deadlines (d) override other conditions. If d is true, assign P0.
- **MX-mx12-h18**: Service failure (a) always overrides other factors. If a is true, assign P0.
- **MX-mx12-h07**: Customer impact (b) and urgency (f) are secondary to service failure (a).
- **MX-mx12-h16**: Customer impact (b) with available workaround (c) assigns P2.
- **MX-mx12-h05**: Conflicting factors (e.g., deadline vs. schedule follow-up) require strict condition ordering.

## Execution Checklist
1. **Check service failure (a)**: Is the internal service running normally?  
   - This email: **False** (service is normal).  
2. **Check customer impact (b)**: Is the customer's work unaffected?  
   - This email: **False** (customer confirms work is unaffected).  
3. **Check workaround availability (c)**: Is a workaround explicitly available?  
   - This email: **True** (workaround is available).  
4. **Check deadline (d)**: Is a deadline explicitly stated?  
   - This email: **False** (no deadline mentioned).  
5. **Check sender role (e)**: Is the sender an executive?  
   - This email: **False** (sender is a Project Specialist).  
6. **Check explicit urgency (f)**: Does the sender request urgent action?  
   - This email: **False** (sender requests to follow usual schedule).  

**Priority Determination**:  
- Conditions a, b, d, e, f are all false.  
- Workaround availability (c) is true, but it is not a priority condition.  
- Since no condition (a-d) is true, the default **P3** applies.

## Cautions
- Always evaluate conditions in strict order.  
- Conflicting facts (e.g., deadline vs. schedule follow-up) require careful parsing of email content.  
- The default (P3) applies only when none of the six conditions are met.  
- Sender role (e) and explicit urgency (f) are secondary to service failure (a) and customer impact (b).  
- Workaround availability (c) is not a priority condition on its own.  
- Deadlines (d) override other conditions if true.  
- Service failure (a) is the highest priority condition.