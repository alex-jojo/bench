

## Core Evaluation Rule
Always evaluate conditions in the specified order (Condition 1 → Condition 2 → Condition 3). Apply the first condition that evaluates to true, regardless of other facts.

## Promotion Selection Workflow
1. Check Condition 1 using its associated fact
2. If true, select its mapped promotion
3. If false, check Condition 2 using its fact
4. If true, select its mapped promotion
5. If false, check Condition 3 using its fact
6. If true, select its mapped promotion
7. If all false, select the default promotion

## Default Promotion Rule
Use the default promotion **only** when all three conditions are explicitly false. Do not assume default applies when conditions are unmet or unknown.

## Fact Mapping Discipline
Each fact (a-f) appears exactly once across conditions. Never reuse facts across conditions or assume implicit mappings between facts and promotions.
