

## Condition Evaluation Order
Always evaluate conditions in the specified sequence: Condition 1 → Condition 2 → Condition 3. Use the first true condition; if all are false, apply the default.

## Fact Mapping Rules
- **a** = Service failure reported (explicitly stated)
- **b** = Customer business affected (explicitly stated)
- **c** = No workaround available (explicitly stated)
- **d** = Deadline stated (any explicit date/time)
- **e** = Sender is executive (role explicitly stated)
- **f** = Urgent action requested (explicit request for urgency)

## Priority Mapping Logic
- **P0**: Condition 1 ((a AND b) OR c)
- **P1**: Condition 2 (d OR e)
- **P2**: Condition 3 (f)
- **P3**: Default (all conditions false)

## Critical Evaluation Heuristics
1. Never assume a fact is true unless explicitly stated in the email
2. Deadline (d) includes any explicit date/time reference
3. 'Urgent' language (f) must be explicit request, not general statement
