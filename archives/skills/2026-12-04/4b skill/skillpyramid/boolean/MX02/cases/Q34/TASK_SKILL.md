# Email Priority Evaluation Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To systematically evaluate email priority based on a predefined order of conditions, ensuring the highest urgency is addressed first. The priority is determined by checking conditions in the sequence: (a) service failure, (b) customer impact + no workaround, (c) deadline, (d) executive sender or urgent request. The first true condition dictates the priority level (P0–P3).

## Possible Strategies
1. **Check for service failure (a)**: If the email reports a service failure, assign P0.
2. **Check for customer impact + no workaround (b AND c)**: If the customer's business is affected and no workaround exists, assign P1.
3. **Check for deadline (d)**: If a deadline is stated, assign P2.
4. **Check for executive sender (e) or urgent request (f)**: If the sender is an executive or explicitly asks for urgent action, assign P2.
5. **Default to P3**: If none of the conditions are true, assign P3.

## Retrieved Lessons
- **Email Priority Evaluation Sequence**: Ensures conditions are checked in the correct order (a → b AND c → d, e, f → default) and maps to priority levels.
- **MX-mx02-h06**: Delegates to the standardized sequence for strict condition evaluation.
- **MX-mx02-h14**: Uses the sequence to resolve conflicts between service failures, customer impact, and executive involvement.

## Execution Checklist
1. **Check Condition a (Service Failure)**:  
   - The email states: "Our technical team has confirmed that the internal processing service has failed and has not yet recovered." → **a is true**.  
   - Assign **P0** and finalize.

2. **Check Condition b AND c (Customer Affected + No Workaround)**:  
   - Customer's business is blocked (b is true).  
   - No workaround is available (c is true).  
   - However, **a is already true**, so this step is skipped.

3. **Check Condition d (Deadline)**:  
   - The email states: "We have not agreed on a delivery date or completion deadline for this request." → **d is false**.

4. **Check Condition e (Executive Sender) or f (Urgent Request)**:  
   - Sender is an executive (e is true).  
   - The email says: "Please follow up on the usual schedule and acknowledge receipt." → **f is false** (no explicit urgent request).  
   - However, **a is already true**, so this step is skipped.

## Cautions
- Conditions must be evaluated in strict order.  
- The default (P3) applies only when none of the conditions are met.  
- Executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated in the policy.  
- The email's request to follow the usual schedule (f is false) does not affect the priority determined by condition a.  

Current observations and environment feedback always override this skill.