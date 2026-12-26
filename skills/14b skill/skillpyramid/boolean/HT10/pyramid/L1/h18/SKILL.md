---
name: HT-ht10-h18
description: |
  Selects Yunbo Hotel when condition **a** is true using the shared single-condition-hotel-selector framework.
---

# HT-HT10-H18 - Condition-A-Yunbo-Hotel-Selector

## Purpose  
Determine the contract hotel based on condition **a** (meeting starts before 09:00 on the day after check-in) by delegating evaluation to the shared single-condition-hotel-selector.

## When to Use  
- When evaluating hotel selection for a business trip.  
- When condition **a** is explicitly true and maps to **Yunbo Hotel** via the shared framework.  

## Inputs / Expected Context  
- Condition **a** (meeting starts strictly before 09:00 on the day after check-in).  
- Hotel mapping: **a** → **Yunbo Hotel**.  
- Full set of conditions (a-f) for fallback logic if **a** is false.  

## Workflow  
1. [reuse skill: single-condition-hotel-selector | when: condition **a** is true | provides: hotel selection based on condition **a**]  
2. If the shared skill confirms condition **a** is true, **Yunbo Hotel** is selected as the output.  
3. If condition **a** is false, defer to the next condition in the hierarchy or the default hotel selection.  

## Verification  
- Confirm condition **a** is true (e.g., meeting starts at 08:30 on the day after check-in).  
- Validate **Yunbo Hotel** is selected via the shared single-condition-hotel-selector.  

## Constraints / Guardrails  
- Condition **a** must be evaluated in the correct order relative to other conditions (e.g., **d** takes precedence over **a**).  
- This skill assumes the shared framework handles fallback logic and hotel mapping.  

## Output  
- **Yunbo Hotel** when condition **a** is true (via single-condition-hotel-selector), otherwise defer to fallback logic.
