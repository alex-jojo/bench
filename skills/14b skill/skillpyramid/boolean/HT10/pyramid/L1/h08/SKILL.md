---
name: HT-ht10-h08
description: |
  **Skill for Instance H08** with condition-a-based hotel selection using shared logic
---

# HT-Instance-H08-Condition-A-Selector

## Purpose  
Select **Qinglan Hotel** when condition **a** (meeting starts strictly before 09:00 after check-in) is true, leveraging the shared single-condition-hotel-selector framework for evaluation.

## When to Use  
- When evaluating hotel selection for a business trip where condition **a** is explicitly true.  
- When prioritizing condition **a** over other conditions (e.g., **d**, **c**) as per instance-specific guidance.  

## Inputs / Expected Context  
- **Condition a** status (e.g., meeting at 08:30).  
- Full set of conditions (a-f) for fallback logic if **a** is false.  
- Hotel mapping for **a** → **Qinglan Hotel**.  

## Workflow  
1. [reuse skill: single-condition-hotel-selector | when: condition a is true | provides: hotel selection based on condition a]  
2. If the shared skill confirms **a** is true, accept **Qinglan Hotel** as the output.  
3. If **a** is false, defer to the next condition in the hierarchy or default selection.  

## Verification  
- Confirm **a** is true (e.g., meeting at 08:30) via the shared skill's evaluation.  
- Validate **Qinglan Hotel** is selected as the output.  

## Constraints / Guardrails  
- Condition **a** must be evaluated before other conditions (e.g., **d**) per task rules.  
- This skill assumes the shared skill correctly handles evaluation order and fallback logic.  

## Output  
- **Qinglan Hotel** when condition **a** is true, as per instance-specific prioritization.
