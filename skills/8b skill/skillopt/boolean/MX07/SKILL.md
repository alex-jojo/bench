

## Condition Priority Rule
Always evaluate conditions in this order: f → d → e → b → a → c. The first true condition determines the priority.

## Deadline Recognition Rule
Any explicit deadline statement (e.g., 'must be completed by 09:00') triggers condition d, overriding lower priority conditions.

## Condition Evaluation Rules
1. Check if sender is executive (e) → P0
2. Check if deadline exists (d) → P1
3. Check if no workaround (c) → P2
4. Check if customer's business is affected (b) → P1
5. Check if service failure reported (a) → P0
6. Default to P3 if all false

## Priority Mapping
- First true condition determines priority:
  - (f) = P0
  - (d) = P1
  - (e) = P0
  - (b) = P1
  - (a) = P0
  - (c) = P2
- Default: P3 if all conditions false
