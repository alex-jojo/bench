# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on six conditions: service failure, customer impact, workaround availability, deadline, sender role, and explicit urgency.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If a is false, check customer impact (b). If true, assign P1.
3. If b is false, check workaround availability (c). If true, assign P2.
4. If c is false, check deadline (d). If true, assign P0.
5. If d is false, check sender role (e). If true, assign P1.
6. If e is false, check explicit urgency (f). If true, assign P0.
7. If none apply, default to P3.

## Retrieved Lessons
- **MX-mx12-h18**: Service failure (a) takes precedence over other factors, assigning P0.
- **MX-mx12-h02**: Deadline (d) overrides other conditions if true, but service failure (a) is checked first.
- **MX-mx12-h06**: Service failure (a) and urgent request (f) together assign P0.
- **MX-mx12-h16**: Customer impact (b) with available workaround (c) assigns P2.
- **MX-mx12-h05**: Conflicting conditions require strict order evaluation.

## Execution Checklist
1. **Check service failure (a)**: Is the internal service reported as failed?  
   - Yes (email states "internal processing service has failed").  
2. **Check customer impact (b)**: Is the customer's work blocked?  
   - Yes (customer confirmed work is blocked).  
3. **Check workaround availability (c)**: Is no workaround available?  
   - Yes (email states "no workaround available").  
4. **Check deadline (d)**: Is a deadline explicitly stated?  
   - Yes (delivery must be completed by 09:00 on November 10).  
5. **Check sender role (e)**: Is the sender an executive?  
   - Yes (COO).  
6. **Check explicit urgency (f)**: Does the sender request urgent action?  
   - No (sender asks to follow usual schedule).  

**Priority Determination**:  
- **a (service failure)** is true and checked first → **P0**.

## Cautions
- Always evaluate conditions in strict order (a → b → c → d → e → f).  
- Explicit deadlines (d) and executive roles (e) do not override service failure (a) if a is true.  
- If a service failure (a) is confirmed, prioritize P0 regardless of other factors.  
- Current observations and environment feedback always override this skill.