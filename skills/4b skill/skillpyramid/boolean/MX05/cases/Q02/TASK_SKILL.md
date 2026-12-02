# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To classify the priority of an email (P0-P3) based on predefined conditions related to service failures, business impact, workarounds, deadlines, executive involvement, and urgent requests.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. Else, check if the customer's business is affected (b). If true, assign P1.
3. Else, check if no workaround is available (c). If true, assign P2.
4. Else, check if a deadline is stated (d). If true, assign P1.
5. Else, check if the sender is an executive (e). If true, assign P1.
6. Else, check if the sender explicitly asks for urgent action (f). If true, assign P0.
7. Default: Assign P3 if none of the conditions are met.

## Retrieved Lessons
- **Hierarchical-priority-assessment**: Evaluates conditions in strict order (a → b → c → d → e → f) to determine priority.
- **MX-mx05-h06**: Ensures "no workaround available" (c) overrides other conditions, enforcing P2 when c is true.
- **MX-mx05-h07**: Uses a standardized framework to evaluate all six conditions in sequence.

## Execution Checklist
- **Check condition a**: The email reports a service failure?  
  ✅ Yes (internal processing service failed).  
- **Check condition b**: Is the customer's business affected?  
  ❌ No (customer confirms work is unaffected).  
- **Check condition c**: Is no workaround available?  
  ✅ Yes (no workaround is explicitly stated).  
- **Check condition d**: Is a deadline stated?  
  ✅ Yes (delivery must be completed by 09:00 on November 10).  
- **Check condition e**: Is the sender an executive?  
  ❌ No (sender is a Project Specialist).  
- **Check condition f**: Does the sender explicitly ask for urgent action?  
  ✅ Yes ("This is urgent. Please act immediately...").  

**Priority Assignment**:  
- Since condition a (service failure) is true, **P0** is assigned immediately.  
- However, condition c (no workaround) and f (urgent request) are also true, but they are evaluated after a.  
- The framework prioritizes the first true condition in the hierarchy, so **P0** is the correct priority.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).  
- "No workaround available" (c) takes precedence over deadlines (d) or executive involvement (e) when explicitly true.  
- The default (P3) applies only if none of the conditions are met.  
- Environment feedback always overrides the skill's output.