---
name: HT-ht10-h20
description: |
  **Skill:**
---

Delegates hotel selection to the single-condition-hotel-selector when the lead guest's intercity leg is a train (b = true) **AND** the stay covers at least three consecutive nights (c = true).  

**Unresolved Alternatives:**  
- Other combinations of conditions (e.g., d = true with different facts) might also map to Songting Hotel in other cases, but this example only confirms the (b AND c) rule.  
- The default option (Qinglan Hotel) remains untested in this instance.

# HT-HT10-H20 - Songting Hotel Selector

## Purpose  
Select **Songting Hotel** when the lead guest's intercity leg is a train (b = true) **AND** the stay covers at least three consecutive nights (c = true).

## When to Use  
- When evaluating hotel selection for a business trip.  
- When the lead guest's intercity leg is a train (b = true) and the stay covers at least three consecutive nights (c = true).

## Inputs / Expected Context  
- The lead guest's intercity leg type (train, bus, flight, car).  
- Whether the stay covers at least three consecutive nights (c = true).  
- Full set of conditions (a-f) for fallback logic if the primary condition is false.  

## Workflow  
1. [reuse skill: single-condition-hotel-selector | when: (b = true AND c = true) | provides: hotel selection based on condition]  
2. If the condition (b AND c) is true, select **Songting Hotel**.  
3. If false, defer to the next condition in the hierarchy or the default hotel selection.

## Verification  
- Confirm the condition (b = true AND c = true) is met.  
- Validate that **Songting Hotel** is selected as the output.  

## Constraints / Guardrails  
- The condition must be evaluated in the correct order per task rules (e.g., **d** takes precedence over **a**).  
- This skill does not handle scenarios where multiple conditions are true or the condition is false.  

## Output  
- **Songting Hotel** when the associated condition (b AND c) is true.
