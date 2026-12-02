

## Priority Condition Evaluation Order
1. If (e AND f) is true → P0
2. If (f) is true → P1
3. If (a AND d) is true → P1
4. If (a AND c) is true → P2
Default: P3

## Priority Evaluation Rules
1. Always evaluate conditions in strict order: Condition 1 → Condition 2 → Condition 3
2. For each condition, check if any of its component facts are true according to the task structure
3. If a condition is true, apply its corresponding priority label immediately
4. Only use the default priority if all three conditions are explicitly false

## Default Priority Rule
- The default priority (P3) should only be applied when all three conditions are explicitly false, not when facts are missing or ambiguous

## Urgency Override Rule
When f (explicit urgency request) is true, it overrides all other conditions except e (executive sender). If both e and f are true, prioritize P0 regardless of other facts.
