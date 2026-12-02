

## Evaluate Conditions in Order
1. Check each condition sequentially (Condition 1 → Condition 2 → Condition 3)
2. For each condition, verify if its required facts are met using the order data
3. Select the promotion label associated with the first true condition
4. Only use the default 'No promotion' if all three conditions are false

## Fact-to-Condition Mapping
Each of the six facts (a-f) is used exactly once across the three conditions. Map facts to conditions systematically, ensuring no fact is reused.

## Default Promotion Logic
Only apply the default promotion ('No promotion') if all three conditions are explicitly false. Do not assume default unless all conditions are confirmed false.

## Label Assignment Rules
Each condition and the default map to distinct labels. Ensure the label corresponds to the first true condition, not any other condition or the default.
