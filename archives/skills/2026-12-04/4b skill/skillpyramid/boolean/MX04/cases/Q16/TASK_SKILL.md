# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, workaround availability, urgency, and sender role.

## Possible Strategies
1. Check for service failure (a), customer impact (b), or no workaround (c) first.  
2. If none are true, evaluate urgency (f), executive status (e), or deadline (d).  
3. Default to P3 if all conditions are false.

## Retrieved Lessons
- **MX-mx04-h06**: Customer impact (b) maps to P1.  
- **MX-mx04-h01**: Executive status (e) maps to P1.  
- **MX-mx04-h05**: Service failure with no workaround (a and c) maps to P3.  
- **MX-mx04-h04**: Urgent request (f) maps to P0 if no executive status (e) or deadline (d).  

## Execution Checklist
- **Check condition a (service failure)**: False (service is running normally).  
- **Check condition b (customer impact)**: True (customer's work is blocked).  
- **Check condition c (no workaround)**: False (workaround is available).  
- **Check condition d (deadline)**: False (no agreed deadline).  
- **Check condition e (executive status)**: False (sender is a Project Specialist).  
- **Check condition f (urgent request)**: True (sender asks for immediate action).  

**Decision**: Condition b (customer impact) is true, so priority is **P1**.  

## Cautions
- Conditions are evaluated in strict order: a → b → c → d → e → f.  
- Executive status (e) only overrides if a, b, c are false.  
- Urgency (f) and deadline (d) only apply if no executive status (e) or service failure (a).  
- Always prioritize the first true condition in the ordered evaluation.  

Current observations and environment feedback always override this skill.