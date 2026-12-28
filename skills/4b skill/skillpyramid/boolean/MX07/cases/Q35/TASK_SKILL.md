# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a structured condition-checking process based on service failure, customer impact, workaround availability, deadline, executive status, and urgent request.

## Possible Strategies
- Check for service failure (a) first, as it is the most critical condition.
- If service failure is not present, evaluate customer business impact (b).
- If neither a nor b applies, check for no workaround availability (c).
- If none of a, b, or c are true, assess the deadline (d) and executive status (e).
- If deadline or executive status applies, prioritize accordingly.
- If no conditions are met, default to P3.

## Retrieved Lessons
- **priority-determination**: Evaluates conditions in sequence (a → b → c → d → e → f) with specific priority rules.
- **MX-mx07-h06**: Ensures conditions are evaluated in strict order with guardrails.
- **MX-mx07-h05**: Uses standardized condition-checking for priority assignment.
- **MX-mx07-h08**: Emphasizes deadline and executive status as high-priority factors.
- **MX-mx07-h09**: Prioritizes service failure over other conditions.
- **MX-mx07-h11**: Ensures all six facts are evaluated in sequence.

## Execution Checklist
1. **Service Failure (a)**: Is the email reporting a service failure?  
   - **True**: Assign P0 (most urgent).  
   - **False**: Proceed to next condition.

2. **Customer Business Affected (b)**: Is the customer's business impacted?  
   - **True**: Assign P1.  
   - **False**: Proceed to next condition.

3. **No Workaround Available (c)**: Is there no available workaround?  
   - **True**: Assign P2.  
   - **False**: Proceed to next condition.

4. **Deadline Stated (d)**: Is there a stated deadline?  
   - **True**: Assign P0 (deadline overrides other conditions).  
   - **False**: Proceed to next condition.

5. **Sender is Executive (e)**: Is the sender an executive?  
   - **True**: Assign P2 (executive status takes precedence over customer impact).  
   - **False**: Proceed to next condition.

6. **Urgent Request (f)**: Does the sender explicitly ask for urgent action?  
   - **True**: Assign P0 (urgent request overrides all conditions except service failure).  
   - **False**: Default to P3.

## Cautions
- **Order Matters**: Conditions must be evaluated in strict sequence (a → b → c → d → e → f).  
- **Deadline and Executive Status**: These conditions override customer impact (b) and other factors if applicable.  
- **Urgent Request**: Overrides all conditions except service failure (a).  
- **Workaround Availability**: Takes precedence over customer impact (b).  
- **Default to P3**: If none of the conditions apply, the priority is P3.  

Current observations and environment feedback always override this skill.