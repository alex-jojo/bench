# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by evaluating service failure, urgent requests, business impact, deadlines, and sender role according to organizational policy.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0 immediately.
2. If no service failure, evaluate if the sender is an executive (e) or explicitly requests urgent action (f). If true, assign P0.
3. If neither (e) nor (f), check if the customer's business is affected (b) or a deadline (d) exists. If true, assign P1.
4. If no urgent factors, check for no workaround (c) or other impacts. If true, assign P2.
5. Default to P3 if none of the above conditions apply.

## Retrieved Lessons
- **mx-mx05-h05**: Service failure (a) is the highest priority trigger, overriding all other conditions.
- **mx05-h08-priority-evaluation**: Executive sender (e) and urgent requests (f) are secondary P0 triggers after service failure.
- **mx05-h15-priority-evaluation**: Deadlines (d) and business impact (b) are evaluated after primary conditions.
- **mx05-h18-priority-determination**: No workaround (c) and deadline (d) are P1 triggers when primary conditions fail.

## Execution Checklist
1. **Check service failure (a)**: "internal processing service has failed" → **True**  
   - Assign **P0** immediately (per mx-mx05-h05 and mx05-h15-priority-evaluation).  
   - Skip remaining conditions as service failure takes precedence.

2. **Verify urgency (f)**: "This is urgent. Please act immediately" → **True**  
   - Confirms urgency but does not override service failure (a).

3. **Deadline (d)**: "delivery must be completed by 09:00 on November 10" → **True**  
   - Would trigger P1 if service failure (a) were false.

4. **Business impact (b)**: "customer has confirmed their work is proceeding normally" → **False**  
   - No impact on business.

5. **No workaround (c)**: "There is currently no workaround available" → **True**  
   - Would trigger P1 if service failure (a) were false.

## Cautions
- **Strict condition order**: Service failure (a) > urgency (f) > deadline (d) > business impact (b).  
- **No workaround (c)** only triggers P0 if service failure (a) is false.  
- **Deadline (d)** and **business impact (b)** are evaluated only after service failure (a) and urgency (f) are confirmed false.  
- **Executive sender (e)** is not applicable here (sender is Project Specialist).

Current observations and environment feedback always override this skill.