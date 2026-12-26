# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority levels (P0-P3) using a hierarchical evaluation of conditions based on organizational policy.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check for service failure + business impact (P0)
2. Check for no workaround + deadline (P1)
3. Check for executive sender or urgent request (P2)
4. Default to P3 if none apply

## Retrieved Lessons
- The priority-evaluation-framework establishes the core condition ordering logic, emphasizing strict evaluation sequence and explicit requirement for both factors in each condition.
- MX-mx03-h05 highlights that while deadline (d) or no workaround (c) alone might suggest P1 in some cases, the official policy requires both to be true for P1.
- MX-mx03-h02 clarifies that even with multiple critical factors (a, b, c, f), absence of deadline (d) prevents P0 classification.

## Execution Checklist
1. **Identify service failure (a)**: Check if email reports service failure
2. **Check business impact (b)**: Confirm if customer's work is affected
3. **Evaluate Condition 1 (P0)**: If a=TRUE AND b=TRUE → Assign P0
4. **Check workaround availability (c)**: Determine if workaround exists
5. **Check deadline (d)**: Identify if completion deadline is stated
6. **Evaluate Condition 2 (P1)**: If c=FALSE AND d=TRUE → Assign P1
7. **Check sender role (e)**: Verify if sender is executive
8. **Check urgency request (f)**: Determine if explicit urgent action requested
9. **Evaluate Condition 3 (P2)**: If e=TRUE OR f=TRUE → Assign P2
10. **Default to P3**: If none of above conditions met

## Cautions
- Strictly follow condition evaluation order - later conditions do not override earlier ones
- A deadline (d) alone does not trigger P1 unless paired with no workaround (c)
- "Follow usual schedule" explicitly negates urgency request (f)
- Executive sender (e) or urgency request (f) only triggers P2 if Conditions 1 and 2 are false
- Default to P3 only when all three conditions are false

Current observations and environment feedback always override this skill.