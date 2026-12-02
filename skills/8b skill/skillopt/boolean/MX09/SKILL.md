

## Condition Evaluation Rules
1. Check condition f (urgent request) first - if true, assign P0
2. If f is false, check condition d (deadline) - if true, assign P1
3. If d is false, check condition b (business impact) - if true, assign P2
4. If all false, use default P3

## Condition Priority Rules
1. Check if email reports service failure (a) - P0
2. If not, check if customer business is affected (b) - P1
3. If not, check if no workaround exists (c) - P2
4. If not, check if deadline exists (d) - P1
5. If not, check if sender is executive (e) - P1
6. If not, check for explicit urgent request (f) - P0
7. Default to P3 if all conditions fail

## Deadline Priority Clarification
Any stated deadline (even distant) automatically triggers P1 priority, overriding other factors unless explicitly overridden by higher-priority conditions

## Condition Evaluation Rule
Always check conditions in this order: (a) service failure, (b) customer impact, (c) no workaround. If any condition is true, use its mapped priority. Only use P3 if all conditions are false.
