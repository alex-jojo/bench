---
name: HT-HT10-H01 - Condition-A-Hechuan-Hotel-Selector
description: |
  Uses the single-condition-hotel-selector to map condition **a** (early morning meeting) to **Hechuan Hotel**, overriding other conditions when true.
---

# HT-HT10-H01 - Condition-A-Hechuan-Hotel-Selector

## Purpose  
Select **Hechuan Hotel** when condition **a** (first meeting on day after check-in is strictly before 09:00) is true, using the shared single-condition-hotel-selector framework.

## When to Use  
- When evaluating hotel selection for a business trip.  
- When condition **a** is explicitly true and no higher-priority condition (e.g., **d**) is active.  

## Inputs / Expected Context  
- The specific condition **a** (meeting time < 09:00 on day after check-in).  
- The full set of conditions (a-f) for fallback logic if **a** is false.  

## Workflow  
1. [reuse skill: single-condition-hotel-selector | when: condition **a** is true | provides: hotel selection based on condition **a**]  
2. If condition **a** is true, the selector returns **Hechuan Hotel** as the output.  
3. If **a** is false, defer to the next condition in the hierarchy or the default hotel selection.  

## Verification  
- Confirm **a** is true (e.g., meeting at 08:45 on day after check-in).  
- Validate that **Hechuan Hotel** is selected as the output via the selector.  

## Constraints / Guardrails  
- Condition **a** must be evaluated before lower-priority conditions (e.g., **d**).  
- This skill assumes the selector correctly implements condition **a** logic.  

## Output  
- **Hechuan Hotel** when condition **a** is true, or fallback to next condition/hotel if **a** is false.
