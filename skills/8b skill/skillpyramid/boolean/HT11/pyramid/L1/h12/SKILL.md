---
name: HT-ht11-h12
description: |
  Determines hotel selection based on condition evaluation order and trip itinerary
---

# Hotel Selection Based on Condition Evaluation

## Purpose
Selects the appropriate hotel by evaluating conditions in a strict order (a → b → c) and applying the first true condition.

## When to Use
When selecting a hotel for a business trip with specific itinerary conditions and arrival requirements.

## Inputs / Expected Context
- Trip itinerary with check-in date, meeting times, and travel details
- Lead guest's intercity travel method and arrival time
- Number of trip participants and stay duration

## Workflow
1. [reuse skill: condition-evaluation-order | when: evaluating conditions | provides: strict a→b→c order]
2. Check if condition `a` (meeting before 09:00) is true
3. If `a` is false, check condition `b` (train intercity arrival)
4. If `b` is false, check condition `c` (three consecutive nights)
5. If all three are false, use the default hotel selection
6. Apply the first true condition's hotel mapping rule

## Verification
Confirm the hotel selection aligns with the first true condition in the evaluation sequence and trip requirements.

## Constraints / Guardrails
- Conditions must follow the strict a→b→c evaluation order
- No condition can override the sequence or default selection logic
- Requires accurate input about meeting times, travel methods, and stay duration

## Output
The hotel selected based on the first true condition in the evaluation sequence
