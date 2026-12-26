# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on specific conditions related to service failure, customer impact, workaround availability, deadlines, executive sender, and urgent requests.

## Possible Strategies
Evaluate the email against six conditions in order: service failure (a), customer impact (b), no workaround (c), deadline (d), executive sender (e), and urgent request (f). The first true condition determines the priority. If none are true, use the default (P3).

## Retrieved Lessons
- **MX-mx03-h09**: If a service failure is reported (a) and the sender is an executive (e), but the customer is unaffected (b) and no deadline is set (d), the priority is **P2**.
- **MX-mx03-h15**: If a service failure is reported (a) and no workaround is available (c), the priority is **P0** unless an explicit urgency request (f) is false and a deadline (d) is not present.
- **MX-mx03-h18**: If a deadline (d) is present, the priority is **P1** unless overridden by other conditions.
- **MX-mx03-h04**: No workaround (c) maps to **P1** if the customer is unaffected (b) is false.
- **MX-mx03-h02**: Multiple high-priority factors (a, b, c, f) may require re-evaluation of condition order.

## Execution Checklist
1. **Service Failure (a)**: Is the internal processing service confirmed to have failed?  
   - **True**: Priority is **P0** (unless overridden by other conditions).  
   - **False**: Proceed to next condition.

2. **Customer Impact (b)**: Is the customer's business affected?  
   - **True**: Priority is **P1** (unless overridden by other conditions).  
   - **False**: Proceed to next condition.

3. **No Workaround (c)**: Is there currently no workaround available?  
   - **True**: Priority is **P1** (unless overridden by other conditions).  
   - **False**: Proceed to next condition.

4. **Deadline (d)**: Is there a stated deadline for completing the work?  
   - **True**: Priority is **P1** (unless overridden by other conditions).  
   - **False**: Proceed to next condition.

5. **Executive Sender (e)**: Is the sender an executive?  
   - **True**: May influence priority if other conditions are false.  
   - **False**: Proceed to next condition.

6. **Urgent Request (f)**: Does the sender explicitly ask for urgent or immediate action?  
   - **True**: Priority is **P0**.  
   - **False**: Default to **P3** if no other conditions are true.

## Cautions
- Conditions must be evaluated in the specified order.  
- Executive sender (e) and urgent request (f) are not part of the three primary conditions but may influence the outcome if conditions a-d are false.  
- If a deadline (d) is present, it may override other conditions, but only if it is the first true condition.  
- Ensure that all conditions are evaluated strictly according to the problem's priority hierarchy.  
- The presence of a deadline (d) alone, even without a workaround, warrants **P1** due to its urgency.