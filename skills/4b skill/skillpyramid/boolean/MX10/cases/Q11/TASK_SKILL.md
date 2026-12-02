# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If a is false, check if the customer's business is affected (b). If true, assign P1.
3. If b is false, check if no workaround is available (c). If true, assign P2.
4. If none of a, b, c are true, default to P3.

## Retrieved Lessons
- **Service failure (a)**: If reported, prioritize P0 (MX-mx10-h04, MX-mx10-h10).
- **Customer impact (b)**: If the customer's business is affected, prioritize P1 (MX-mx10-h13, MX-mx10-h03).
- **No workaround (c)**: If no workaround is available, prioritize P2 (MX-mx10-h14, MX-mx10-h20).
- **Urgent requests (f)**: Explicit urgency does not override a, b, or c (MX-mx10-h04, MX-mx10-h20).

## Execution Checklist
1. **Check a (service failure)**: Is the email reporting a service failure?  
   - Yes → Assign **P0**.  
   - No → Proceed to check b.  
2. **Check b (customer impact)**: Is the customer's business affected?  
   - Yes → Assign **P1**.  
   - No → Proceed to check c.  
3. **Check c (no workaround)**: Is no workaround available?  
   - Yes → Assign **P2**.  
   - No → Default to **P3**.  
4. **Secondary factors**:  
   - Deadline (d), sender role (e), and urgency (f) are secondary and do not override a, b, or c.  

## Cautions
- Conditions a, b, c take precedence over d, e, f.  
- Ensure all six facts are evaluated exactly once.  
- If the email explicitly states "urgent" (f), it does not override a, b, or c.  
- The default (P3) applies only if none of a, b, c are true.  
- Always prioritize the first true condition in the ordered sequence (a → b → c).  

Current observations and environment feedback always override this skill.