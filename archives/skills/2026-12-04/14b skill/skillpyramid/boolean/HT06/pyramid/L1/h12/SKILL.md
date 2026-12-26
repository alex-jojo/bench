---
name: HT-ht06-h12
description: |
  **Skill:**
---

If the first meeting on the day after check-in is before 09:00 (a is true), the correct hotel is **not** Songting Hotel. This is supported by observation **H12**, where the submission of Songting was incorrect despite a being true.  

**Unresolved Alternatives:**  
- The mapping of conditions to hotels is unclear without explicit rules.  
- Other conditions (e.g., d, e, or the default) may override a in different scenarios.  
- The correct hotel for a = true could be one of the remaining three options (Yunbo, Hechuan, Qinglan), but further data is needed to distinguish them.  

**Instance-Specific Guidance:**  
Prioritize hotels other than Songting when a is true. Verify if other conditions (e.g., d or e) might apply, but in this case, a was the first true condition. If no conditions are met, use the default fallback.

# Hotel Selection for Condition a

## Purpose
Determine the correct hotel when condition a (meeting before 09:00 on the day after check-in) is true or when no conditions are met

## When to Use
When evaluating hotel selection for a business trip itinerary and condition a is true, or when no conditions (a, c, d, b, e, f) are true

## Inputs / Expected Context
- Evaluation of condition a (meeting before 09:00 on the day after check-in)
- Determination that no other conditions (c, d, b, e, f) are true

## Workflow
1. Check if condition a is true (meeting starts before 09:00 on the day after check-in)
2. If a is true, select a hotel other than Songting Hotel (Yunbo, Hechuan, or Qinglan)
3. If no conditions (a, c, d, b, e, f) are true, [reuse skill: default-hotel-selection-when-all-conditions-false | when: all conditions false | provides: default hotel fallback]

## Verification
- Confirm condition a was evaluated and found true or false
- If a is false, ensure other conditions (c, d, b, e, f) were evaluated and found false
- If no conditions are true, verify that the default hotel (Qinglan) was selected via reuse

## Constraints / Guardrails
- Only applicable when evaluating condition a or when no conditions apply
- Cannot override explicit rules for other conditions (c, d, b, e, f) if they are true
- Default fallback only applies when all conditions are explicitly false

## Output
Correct hotel selection based on condition a or default fallback (Qinglan Hotel)
