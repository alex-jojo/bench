---
name: HT-ht10-h11
description: |
  Selects Qinglan Hotel when condition **c** (three consecutive nights) is true, using a shared condition-evaluation framework.
---

# HT-10-H11 - Qinglan Hotel Selector (Condition C)

## Purpose  
Select **Qinglan Hotel** when condition **c** (booking covers at least three consecutive nights) is explicitly true, using a reusable condition-evaluation pattern.

## When to Use  
- When evaluating hotel selection for a business trip.  
- When **condition c** is true and no higher-priority conditions (e.g., **d**) override it.  

## Inputs / Expected Context  
- **Condition c** status (true/false) based on the booking duration.  
- Hotel mapping: **c → Qinglan Hotel**.  
- Full set of conditions (a-f) for fallback logic if **c** is false.  

## Workflow  
[reuse skill: single-condition-hotel-selector | when: condition c is true | provides: hotel selection based on condition-c-Qinglan-Hotel mapping]

## Verification  
- Confirm **condition c** is true (e.g., 3+ consecutive nights).  
- Validate that **Qinglan Hotel** is selected as the output.  

## Constraints / Guardrails  
- Relies on **single-condition-hotel-selector** to handle evaluation order and fallback logic.  
- Only applicable when **condition c** is true and not overridden by higher-priority conditions (e.g., **d**).  

## Output  
- **Qinglan Hotel** when **condition c** is true and no higher-priority conditions are met.
