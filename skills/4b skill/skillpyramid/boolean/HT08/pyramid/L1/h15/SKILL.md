---
name: HT-ht08-h15
description: |
  **Skill:**
---

**Skill:**  
Delegate hotel selection to a shared condition-priority skill that evaluates business trip conditions in order.  

**Explanation:**  
In the provided example, condition **a** was true (meeting at 08:59), and the correct hotel was **Songting Hotel**. This maps directly to the rule that **a** triggers the selection of Songting Hotel. Other conditions (e.g., **c** for 3 nights) were also true but were overridden by **a** being the first valid condition.  

**Unresolved Alternatives:**  
- If **a** is false, but **c** (3 nights) is true, the hotel may depend on other factors (e.g., **d** or **e**), though the example does not clarify this.  
- The mapping of **d** (arrival time) or **e** (first visit) to hotels remains untested in this case.  

**Instance-Specific Guidance:**  
Prioritize **condition a** first. If true, select **Songting Hotel**. Otherwise, evaluate subsequent conditions (e.g., **c**, **d**, **e**, **f**), but the exact hotel selection for these cases is not determined by the example.

# Hotel Selection with Condition Priority

## Purpose
Select the appropriate hotel based on business trip conditions using a prioritized evaluation process.

## When to Use
- When determining hotel selection based on trip conditions
- When the lead guest's arrival method, meeting time, or stay duration meet specific criteria

## Inputs / Expected Context
- Condition a (meeting before 09:00)
- Condition b (train arrival)
- Condition c (three consecutive nights)
- Condition d (arrival after 22:00)
- Condition e (first visit)
- Condition f (multiple guests)

## Workflow
[reuse skill: hotel-selection-condition-priority | when: evaluating hotel selection | provides: prioritized hotel choice based on conditions]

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
