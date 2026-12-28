---
name: HT-ht08-h04
description: |
  **Skill:**
---

**Skill:**  
When the lead guest travels by train (condition b is true), the hotel is selected based on the lead guest's final intercity leg (train). If the first true condition among a, b, c is **b**, the hotel is chosen according to the lead guest's train arrival criteria, not the other conditions. In the given example, the correct hotel is **not Songting Hotel** because the conditions (b = true) do not align with that choice. The correct hotel must be determined by the first true condition, and the example's submission was incorrect due to misalignment with the criteria.  

**Instance-Specific Guidance:**  
- **Condition b (train)** takes precedence if true.  
- **Songting Hotel** is invalid here, as the correct hotel must satisfy the train-related criteria.  
- **Unresolved Alternative:** The hotel selection for condition b may depend on additional unprovided criteria, such as proximity to the train station or hotel availability, which are not explicitly defined in the task.

# Hotel Selection by Condition Priority

## Purpose
Select the appropriate hotel based on the first true condition (a, b, c) in order. If condition b (train arrival) is true, delegate to the shared condition-priority skill for hotel selection.

## When to Use
- When evaluating hotel selection based on business trip conditions
- When the lead guest's arrival method, meeting time, or stay duration meet specific criteria

## Inputs / Expected Context
- Condition a (meeting before 09:00)
- Condition b (train arrival)
- Condition c (three consecutive nights)
- Condition d (arrival after 22:00)
- Condition e (first visit)
- Condition f (multiple guests)

## Workflow
[reuse skill: hotel-selection-condition-priority | when: evaluating hotel selection based on conditions | provides: hotel selection logic]

1. Evaluate conditions in order: a → b → c → d
2. The shared skill handles the prioritization and selection logic based on the first true condition.

## Verification
- Confirm the first true condition in the evaluation order
- Validate the corresponding hotel selection matches the condition
- Ensure the default is used when all conditions are false

## Constraints / Guardrails
- Prioritize condition b (train arrival) over other conditions
- Ensure condition a (meeting time) is evaluated before condition b
- Maintain compatibility with other conditions (c, d, e, f) when applicable

## Output
Hotel selection based on first true condition (a, b, c) or default (Qinglan Hotel)
