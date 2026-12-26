# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluates email priority by checking conditions in order, with the first true condition determining the priority level (P0-P3) based on organizational policy.

## Possible Strategies
1. Check if the email reports a service failure (a) → P0
2. If not, verify if the customer's business is affected (b) AND no workaround exists (c) → P1
3. If not, check for a stated deadline (d), executive sender (e), or explicit urgent request (f) → P2
4. Default to P3 if all conditions are false

## Retrieved Lessons
- **mx-email-priority-evaluation**: Use standardized condition evaluation workflow with strict order
- **evaluate-priority-conditions**: Prioritize service failure (a) over all other conditions
- **mx08-h08-priority-eval**: Ensure customer impact (b) and no workaround (c) together trigger P1
- **mx-email-priority-evaluation**: Executive status (e) and urgent requests (f) only influence priority if earlier conditions are false
- **mx-mx08-h16**: Deadlines (d) are secondary to service failures (a) and customer impact (b)

## Execution Checklist
- **Check service failure (a)**: "internal processing service is running normally" → **false**
- **Check customer impact (b) AND no workaround (c)**: "customer's work is blocked" (b=true) AND "no workaround available" (c=true) → **true** → **Assign P1**
- **Check deadline (d), executive (e), or urgent request (f)**: Not evaluated since previous condition was true
- **Default to P3**: Not needed since P1 was triggered

## Cautions
- "Follow the usual schedule" negates urgent request (f)
- Executive sender (e) and deadline (d) are secondary to customer impact (b) and no workaround (c)
- Always evaluate conditions in strict order: a → (b AND c) → (d OR e OR f)

Current observations and environment feedback always override this skill.