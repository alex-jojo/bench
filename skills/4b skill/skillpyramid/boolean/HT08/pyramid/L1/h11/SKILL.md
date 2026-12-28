---
name: HT-ht08-h11
description: |
  **Skill Induction:**
---

**Skill Induction:**  
The correct hotel is determined by evaluating conditions in order and delegating to a shared hotel selection logic. When the lead guest's final intercity leg is a train (condition b true), the hotel is selected based on arrival time and stay duration. The example confirms that **Yunbo Hotel** is chosen when condition b is true and arrival is after 22:00.  

**Unresolved Alternatives:**  
- If the intercity leg is a train (b true), but the arrival is before 22:00 (d false), the hotel might differ.  
- If condition b is false (e.g., flight or car), the hotel selection depends on other factors (e.g., meeting time or group size).  

**Instance-Specific Guidance:**  
- **Condition b (train)** overrides other conditions when true.  
- **Arrival after 22:00** (d true) and **three-night stay** (c true) reinforce the selection of Yunbo Hotel in this case.  

**Markdown Skill:**  
```markdown  
[reuse skill: hotel-selection-condition-priority | when: evaluating hotel selection based on business trip conditions | provides: select hotel based on first true condition (a, b, c) or default (d)]
```

# Hotel Selection by Condition Priority

## Purpose
Select the appropriate hotel based on the first true condition (a, b, c) in order. If condition b (train arrival) is true, choose Yunbo Hotel. If condition a (meeting before 09:00) is true, choose Hechuan Hotel. Default is Qinglan Hotel if none apply.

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
1. [reuse skill: hotel-selection-condition-priority | when: evaluating hotel selection based on business trip conditions | provides: select hotel based on first true condition (a, b, c) or default (d)]
2. The shared logic evaluates conditions in order and selects the hotel accordingly.

## Verification
- Confirm the first true condition in the evaluation order
- Validate the corresponding hotel selection matches the condition
- Ensure the default is used when all conditions are false

## Constraints / Guardrails
- Prioritize condition b (train arrival) over other conditions
- Ensure condition a (meeting time) is evaluated before condition b
- Maintain compatibility with other conditions (c, d, e, f) when applicable

## Output
Hotel selection based on first true condition (a, b, c) or default (d)
