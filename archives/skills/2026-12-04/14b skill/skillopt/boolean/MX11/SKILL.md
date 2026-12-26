

## Priority Mapping Rules
- P0: (d AND c)
- P1: (f)
- P2: (a AND b AND e)
- P3: Default (none of the above conditions met)

## Fact Identification Protocol
1. Parse email content to explicitly identify all six facts (a-f) using exact matching:
   - a: Service failure reported
   - b: Customer business affected
   - c: No workaround available
   - d: Deadline explicitly stated
   - e: Sender is executive
   - f: Urgent action explicitly requested

## Condition Evaluation Order
Evaluate conditions in strict sequence: Condition 1 → Condition 2 → Condition 3. Use the first true condition to determine priority. If all are false, apply the default priority.

## Logical Operator Precedence
Always evaluate AND before OR in condition expressions. For example: (a AND b) OR c is evaluated as (a AND b) first, then OR with c.
