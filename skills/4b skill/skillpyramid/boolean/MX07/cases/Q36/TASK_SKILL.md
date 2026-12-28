# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a structured condition-checking process based on service failure, customer impact, workaround availability, deadline, executive status, and urgent request.

## Possible Strategies
- Check for service failure (a), customer impact (b), no workaround (c) in sequence.
- If none of a-c apply, evaluate deadlines (d), executive status (e), and urgent request (f).
- Default to P3 if all conditions are false.

## Retrieved Lessons
- **priority-determination**: Use the structured condition-checking process for a, b, c, d, e, f.
- **MX-mx07-h06**: Evaluate conditions in sequence, prioritizing deadlines and executive status.
- **MX-mx07-h04**: Delegate to priority-determination when no workaround is available (c).
- **MX-mx07-h05**: Use standardized condition-checking for all six factors.
- **MX-mx07-h08**: Evaluate service failure, customer impact, deadlines, executive status, workaround availability, and urgent request.
- **MX-mx07-h09**: Delegate to priority-determination for service failure scenarios.

## Execution Checklist
1. **Check for service failure (a)**: The email reports a service failure?  
   - **False** (service is running normally).

2. **Check for customer impact (b)**: Is the customer's business affected?  
   - **True** (customer's work is blocked).

3. **Check for no workaround (c)**: Is there no workaround available?  
   - **True** (no workaround is available).

4. **Check for deadline (d)**: Is a deadline stated?  
   - **True** (delivery must be completed by 09:00 on November 10).

5. **Check for executive status (e)**: Is the sender an executive?  
   - **False** (sender is a Project Specialist).

6. **Check for urgent request (f)**: Does the sender explicitly ask for urgent action?  
   - **True** ("This is urgent. Please act immediately...").

## Cautions
- Conditions must be evaluated in strict sequence (a → b → c → d → e → f).
- Deadlines (d) and executive status (e) have priority over customer impact (b).
- Urgent requests (f) override all conditions except service failure (a).
- Workaround availability (c) takes precedence over customer impact (b).
- Current observations and environment feedback always override this skill.