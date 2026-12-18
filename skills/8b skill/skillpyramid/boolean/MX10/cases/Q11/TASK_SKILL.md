# Priority Assignment from Email Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns email priority (P0-P3) by evaluating service failure, customer impact, workaround availability, deadlines, executive status, and urgent requests in a defined order.

## Possible Strategies
1. Check if service failure (a) is reported. If true, assign P0.
2. If a is false, check if customer business is affected (b). If true, assign P1.
3. If b is false, check if no workaround exists (c). If true, assign P2.
4. If c is false, check if a deadline (d) is stated. If true, assign P1.
5. If d is false, check if sender is executive (e). If true, assign P2.
6. If e is false, check if urgent action is requested (f). If true, assign P2.
7. If all conditions are false, default to P3.

## Retrieved Lessons
- **Condition-evaluation-for-priority-assignment**: Evaluates six conditions in sequence to determine priority based on organizational policy.
- **mx-mx10-h11**: Assigns P0 when both service failure (a) and customer impact (b) are confirmed.
- **mx-mx10-h01**: Assigns P3 when service failure, customer impact, and workaround conditions are all false.
- **mx-mx10-h13**: Adjusts priority based on workaround availability when service failure and customer impact are present.
- **mx-mx10-h03**: Assigns P2 when customer impact (b) or no workaround (c) is detected.
- **mx-mx10-h19**: Prioritizes service failure (a) over other conditions, triggering full evaluation.

## Execution Checklist
1. **Check service failure (a)**: "Our technical team has confirmed that the internal processing service has failed and has not yet recovered." → **True**
2. **Check customer impact (b)**: "The customer has confirmed that their work is proceeding normally and is unaffected." → **False**
3. **Check workaround availability (c)**: "We have verified that a workaround is available for this request." → **False**
4. **Check deadline (d)**: "We have not agreed on a delivery date or completion deadline for this request." → **False**
5. **Check executive sender (e)**: "Sender role: Project Specialist" → **False**
6. **Check urgent request (f)**: "This is urgent. Please act immediately and reply as soon as possible." → **True**
7. **Default to P3 if all false**: Not applicable here.

## Cautions
- **Condition order**: Evaluate conditions strictly in sequence (a → b → c → d → e → f). Service failure (a) takes precedence over all other conditions.
- **Urgent request (f)**: Does not override service failure (a). If a is true, P0 is assigned regardless of f.
- **Deadline (d)**: Only applies if earlier conditions (a, b, c) are false.
- **Executive sender (e)**: Only applies if earlier conditions are false.

Current observations and environment feedback always override this skill.