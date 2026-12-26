

## Condition Evaluation Protocol
Always evaluate conditions in the specified order (Condition 1 → Condition 2 → Condition 3). For composite conditions, strictly apply logical operators (AND/OR) as defined. Use the first true condition to determine the promotion, ignoring subsequent conditions. Only apply the default promotion if all three conditions are explicitly false.

## Promotion Mapping Rules
Each condition maps to exactly one promotion. If Condition 1 is true, apply its mapped promotion. If Condition 2 is true (and 1 is false), apply its mapped promotion. If Condition 3 is true (and 1-2 are false), apply its mapped promotion. If none are true, apply the default promotion.

## Fact-Condition Alignment
Map facts to conditions explicitly: Condition 1 = (a AND b), Condition 2 = (c AND d), Condition 3 = (e OR f). Evaluate each condition using its defined fact combination.

## Condition Structure Awareness
Each condition combines facts using logical operators (AND/OR). Never assume a direct 1:1 mapping between individual facts and promotion options.
