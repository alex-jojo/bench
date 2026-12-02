

## Condition Evaluation Rules
1. Always evaluate conditions in the specified order (Condition 1 → Condition 2 → Condition 3)
2. Use the first condition that evaluates to true
3. Only use the default promotion if all three conditions are false

## Label-Condition Mapping Guidelines
- Condition 1: (a AND b) → "Double points"
- Condition 2: (c AND e) → "CNY 20 off"
- Condition 3: (d OR f) → "Free shipping"
- Default: "No promotion"

## Fact-Condition Alignment
Each fact (a-f) appears exactly once across the three conditions. Map facts to conditions systematically to avoid overlap or omission during evaluation.

## Membership Status Interpretation
- "Member" status = true
- "Regular customer" status = false
- Always check membership_status field before evaluating condition 1
