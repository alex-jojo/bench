

## Condition Evaluation Protocol
Always evaluate conditions in the specified sequence: Condition 1 → Condition 2 → Condition 3. For each condition, check if its logical combination of facts (using AND/OR operators) is true. Use the first true condition to select the corresponding promotion. If all conditions are false, apply the default promotion.

## Promotion Label Mapping
Each promotion label corresponds to a specific condition:
- "Double points" → Condition 1
- "CNY 20 off" → Condition 2
- "Free shipping" → Condition 3
- "No promotion" → Default (used only when all conditions are false)

## Default Promotion Logic
The default promotion ("No promotion") is only applied when all three conditions are explicitly false. Do not assume default unless all conditions are definitively false.

## Structured Condition Analysis
For each order, explicitly:
1. Check Condition 1 (using its defined facts)
2. If false, check Condition 2
3. If false, check Condition 3
4. If all false, apply default promotion
Always document this evaluation sequence in your reasoning.
