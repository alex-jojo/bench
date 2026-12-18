# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct priority (P0-P3) based on the first applicable condition in the ordered evaluation sequence.

## Possible Strategies
1. Check for service failure (a) - if true, assign **P0** (highest priority)
2. If no service failure, check for business impact (b) and no workaround (c), or deadline (d) - if true, assign **P1**
3. If none of the above, check for executive sender (e) or urgent request (f) - if true, assign **P2**
4. Default to **P3** if all conditions are false

## Retrieved Lessons
- **Condition Order**: Evaluate conditions strictly in sequence (a → b/c/d → e/f). A higher-priority condition overrides lower ones.
- **Service Failure (a)**: A confirmed service failure alone triggers **P0**, regardless of other factors.
- **Deadline (d)**: Only relevant if earlier conditions (a or b/c) are false.
- **Executive Urgency (e/f)**: Secondary to service failure (a) and business impact (b/c/d).

## Execution Checklist
1. **Check for service failure (a)**:  
   - Does the email report a service failure?  
   - **Yes** → Assign **P0**  
   - **No** → Proceed to next condition  

2. **Check for business impact (b) and no workaround (c), or deadline (d)**:  
   - Is the customer's business affected (b)?  
   - Is there no workaround (c)?  
   - Is there a stated deadline (d)?  
   - **Yes** → Assign **P1**  
   - **No** → Proceed to next condition  

3. **Check for executive sender (e) or urgent request (f)**:  
   - Is the sender an executive (e)?  
   - Is there an explicit urgent request (f)?  
   - **Yes** → Assign **P2**  
   - **No** → Assign **P3** (default)  

## Cautions
- **Condition Order**: Always prioritize **a** over **b/c/d**, and **b/c/d** over **e/f**.  
- **Default Rule**: **P3** applies only if all conditions (a, b, c, d, e, f) are false.  
- **Urgency (f)**: A request to follow the usual schedule negates urgency, even if a deadline is near.  
- **Executive Status (e)**: Executive senders do not override service failures (a) or deadlines (d) unless explicitly tied to higher priority in conditions.  

Current observations and environment feedback always override this skill.