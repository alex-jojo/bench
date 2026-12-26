

## Condition Evaluation Order
Always evaluate conditions in this strict sequence: Condition 1 → Condition 2 → Condition 3 → Default. The first true condition determines the priority, regardless of later conditions.

## Fact-to-Condition Mapping
- Condition 1: (a AND b) OR c
- Condition 2: d AND e
- Condition 3: f
Each fact (a-f) appears exactly once across all conditions.

## Default Priority Rule
If all conditions are false, use the default priority (P3) only after confirming no higher-priority conditions are met.

### Common Pitfalls
- Do not assume urgency from executive status alone
- Deadline (d) must be explicitly stated in email text
- 'Follow usual schedule' explicitly negates f (urgency) even with deadlines
