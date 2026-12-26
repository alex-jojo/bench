---
name: HT-ht10-h10
description: |
  Delegates to single-condition-hotel-selector for condition (a AND b AND c) → Qinglan Hotel
---

# HT-HT10-H10 Hotel Selector

## Purpose  
Determine the contract hotel by delegating to the single-condition-hotel-selector for the composite condition (a AND b AND c), which maps to Qinglan Hotel.

## When to Use  
- When the lead guest's first meeting is before 09:00 the day after check-in (a), final intercity leg is a train (b), and the stay is at least 3 nights (c).  
- When the condition (a AND b AND c) is explicitly true and requires selection of Qinglan Hotel.  

## Inputs / Expected Context  
- The condition (a AND b AND c) to evaluate.  
- The hotel associated with this condition: **Qinglan Hotel**.  
- The full set of conditions (a-f) for fallback logic if the primary condition is false.  

## Workflow  
1. [reuse skill: single-condition-hotel-selector | when: (a AND b AND c) is true | provides: hotel selection]  
2. If the condition (a AND b AND c) is true, select **Qinglan Hotel** as the contract hotel.  
3. If the condition is false, defer to the next condition in the hierarchy or the default hotel selection.  

## Verification  
- Confirm (a AND b AND c) is true (e.g., meeting at 08:30, train arrival, 3+ nights).  
- Validate **Qinglan Hotel** is selected as the output.  

## Constraints / Guardrails  
- This skill relies on the single-condition-hotel-selector for evaluation.  
- The condition (a AND b AND c) must be explicitly true for Qinglan Hotel to be selected.  
- Does not handle scenarios where multiple conditions are true or the condition is false.  

## Output  
- **Qinglan Hotel** when the condition (a AND b AND c) is true.
