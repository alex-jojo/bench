---
name: ht-ht02-h17
description: |
  Selects Yunbo Hotel when condition d (arrival at or after 22:00 on check-in date) is the first true condition in the evaluation sequence
---

# Hotel Selection Rule for Yunbo Hotel

## Purpose  
Select Yunbo Hotel when the lead guest arrives at or after 22:00 on the check-in date, and this condition is the first true in the a→b→c→d→e→f evaluation sequence.

## When to Use  
When the evaluation of conditions a through f reveals that condition d is the first true condition (arrival at or after 22:00 on check-in date), and no earlier condition (a, b, or c) is true.

## Inputs / Expected Context  
- Boolean status of conditions a through f (meeting time, intercity transport mode, consecutive nights, arrival time, first visit, group size)  
- Predefined hotel mappings for each condition (managed by the shared evaluation logic)

## Workflow  
1. [reuse skill: core-condition-evaluation-logic | when: evaluating conditions a→b→c→d→e→f | provides: identifies first true condition in sequence]  
2. If the evaluation returns that condition **d** is the first true condition (arrival at or after 22:00 on check-in date), select **Yunbo Hotel**.  
3. This rule overrides other potential mappings (e.g., train travel or multi-night stays) only when condition d is the first true in the sequence.

## Verification  
Confirm that the evaluation process strictly followed a→b→c→d→e→f order and that condition d was the first true condition triggering Yunbo Hotel selection.

## Constraints / Guardrails  
- This rule only applies when condition d is the first true in the sequence.  
- Earlier conditions (a, b, or c) must be explicitly false for this rule to apply.  
- The shared evaluation logic must be used to ensure correct condition ordering.

## Output  
"Yunbo Hotel" when condition d is the first true in the evaluation sequence.
