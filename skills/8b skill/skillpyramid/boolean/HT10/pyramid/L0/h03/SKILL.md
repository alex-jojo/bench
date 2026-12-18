---
name: HT-ht10-h03
description: |
  Hotel selection with condition-order evaluation and instance-specific adjustments
---

## Skill Induction

**Observations for Conditions:**
- **Condition b (train arrival)** is true (intercity train). 
- **Condition a (meeting before 09:00)** is false (meeting at 09:10). 
- **Condition c (3+ consecutive nights)** is true (5 nights). 
- **Condition d (arrival after 22:00)** is true (23:10). 
- **Condition e (first visit)** is true. 
- **Condition f (multiple people)** is false (lead guest alone). 

**Key Inference:**
The first true condition is **b** (train arrival), which maps to a specific hotel. The submitted label "Hechuan Hotel" was incorrect, indicating **b does not map to Hechuan Hotel**. 

**Unresolved Alternatives:**
- The mapping between conditions and hotels is not explicitly defined, leaving ambiguity about which hotel corresponds to **b**. 
- The true condition **d** (arrival after 22:00) may also influence the selection, but it is evaluated after **b**. 

**Instance-Specific Guidance:**
When **b** (train arrival) is true and **d** (arrival after 22:00) is also true, prioritize **b** over **d**. Avoid selecting **Hechuan Hotel** in such cases. Further data is needed to confirm the exact mapping between conditions and hotels.

[reuse skill: condition-order-evaluation | when: selecting hotel based on conditions | provides: determine hotel via condition order]

## Purpose
Determine the correct hotel by evaluating conditions a, b, and c in sequence, selecting the first true condition to trigger the associated hotel selection, while incorporating specific instance observations.

## When to Use
When selecting a hotel based on trip conditions, and the first true condition among a (early meeting), b (train arrival), or c (three consecutive nights) must determine the outcome, with additional considerations for conditions d, e, and f.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the day after check-in
- Condition b: Train intercity leg (true for trains, false for coach/flight/car)
- Condition c: At least three consecutive nights
- Condition d: Arrival at or after 22:00 on check-in date
- Condition e: First visit to destination
- Condition f: At least two people on the trip

## Workflow
1. [reuse skill: condition-order-evaluation | when: selecting hotel based on conditions | provides: determine hotel via condition order]
2. Use the first true condition (a → b → c) to select the associated hotel.
3. If all a, b, c are false, use the default hotel selection based on remaining conditions (d, e, f).
4. Apply instance-specific adjustments: prioritize **b** over **d**, avoid selecting **Hechuan Hotel** when **b** is true.

## Verification
Confirm the first true condition in the sequence (a → b → c) and validate that the associated hotel is selected before evaluating subsequent conditions. Ensure instance-specific adjustments (prioritizing **b** over **d**, avoiding **Hechuan Hotel**) are applied.

## Constraints / Guardrails
- Conditions must be evaluated in strict order: a > b > c.
- The first true condition overrides all others in the sequence.
- The default selection is only used when a, b, c are all false.
- Prioritize **b** over **d** when both are true.
- Avoid selecting **Hechuan Hotel** when **b** is true.

## Output
The hotel selected based on the first true condition (a, b, or c) or the default when all are false, with adjustments for instance-specific rules.
