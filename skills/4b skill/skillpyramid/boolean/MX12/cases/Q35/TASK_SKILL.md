# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on six conditions: service failure, customer impact, workaround availability, deadline, executive sender, and urgent request.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If a is false, check if the customer's business is affected (b). If true, assign P0.
3. If b is false, check if no workaround is available (c). If true, assign P1.
4. If c is false, check if a deadline is stated (d). If true, assign P0.
5. If d is false, check if the sender is an executive (e). If true, assign P0.
6. If e is false, check if urgent action is requested (f). If true, assign P0.
7. If none of the above apply, assign P3.

## Retrieved Lessons
- **MX-mx12-h18**: Service failure (a) directly maps to P0.
- **MX-mx12-h06**: Service failure (a) and urgent request (f) both confirm P0.
- **MX-mx12-h02**: Deadline (d) overrides other conditions to assign P0.
- **MX-mx12-h07**: Service failure (a) with no customer impact (b) assigns P1.

## Execution Checklist
- **Check a (Service Failure)**: Is the email reporting a service failure?  
  - Yes → **P0**  
  - No → Proceed to check b.  
- **Check b (Customer Impact)**: Is the customer's business affected?  
  - Yes → **P0**  
  - No → Proceed to check c.  
- **Check c (No Workaround)**: Is no workaround available?  
  - Yes → **P1**  
  - No → Proceed to check d.  
- **Check d (Deadline)**: Is a deadline stated?  
  - Yes → **P0**  
  - No → Proceed to check e.  
- **Check e (Executive)**: Is the sender an executive?  
  - Yes → **P0**  
  - No → Proceed to check f.  
- **Check f (Urgent Request)**: Is urgent action explicitly requested?  
  - Yes → **P0**  
  - No → **P3**  

## Cautions
- Conditions must be evaluated in strict order. Deadlines and executive involvement only override if they are the first true condition.  
- Workarounds and customer impact are secondary to service failures.  
- The presence of multiple true conditions (e.g., a and d) does not change the priority; the first true condition determines the outcome.  
- Always prioritize **P0** when a service failure (a) is confirmed, regardless of other factors.  
- Current observations and environment feedback always override this skill.