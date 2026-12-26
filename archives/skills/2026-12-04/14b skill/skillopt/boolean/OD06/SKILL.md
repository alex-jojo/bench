

## Condition Evaluation Protocol
1. Evaluate conditions in strict order (Condition 1 → Condition 2 → Condition 3)
2. For each condition, check if its required facts are met
3. Use the first condition that evaluates to true
4. If no conditions are true, apply the default promotion

## Promotion Evaluation Rules
Always evaluate conditions in the specified order (Condition 1 → Condition 2 → Condition 3). Use the first true condition to determine the promotion, ignoring subsequent conditions.

## Fact-Condition Alignment
Each fact (a-f) appears exactly once across the three conditions. Verify which facts compose each condition before evaluating truth values.

## Default Promotion Handling
Only apply the default promotion when all three conditions are explicitly false. Do not assume default promotion if any condition is unknown or unverified.
