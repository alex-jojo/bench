---
name: hotel-selection-framework
description: |
  A standardized procedural schema for evaluating six conditions in a fixed priority order to select a contract hotel, with instance-specific mappings and a default fallback.
---

# Hotel Selection Framework  

## Purpose  
Define a reusable process for selecting contract hotels by evaluating six conditions (a > c > d > e > b > f) in a strict order, using instance-specific mappings to determine the selected hotel.  

## When to Use  
When implementing hotel selection logic for business trip itineraries, ensuring consistency across instances while allowing flexibility in condition-to-hotel mappings.  

## Inputs / Expected Context  
- A business trip itinerary with check-in dates, arrival times, meeting schedules, travel modes, and group size.  
- Predefined boolean evaluations for six conditions (a, c, d, e, b, f).  
- A set of instance-specific skills defining condition-to-hotel mappings.  

## Workflow  
1. **Ordered Condition Evaluation**:  
   - Evaluate conditions in the sequence: **a > c > d > e > b > f**.  
   - Stop at the first true condition and use its associated hotel mapping.  

2. **Instance-Specific Mapping**:  
   - Use the condition-to-hotel mapping defined in the relevant instance skill (e.g., HT-ht05-h01, HT-ht05-h02, etc.).  

3. **Fallback to Default**:  
   - If no conditions are true, apply the default hotel selection rule (typically Qinglan Hotel, as observed in multiple instances).  

## Verification  
- Confirm conditions are evaluated in the exact order: **a > c > d > e > b > f**.  
- Validate that the first true condition triggers the correct hotel via the instance-specific mapping.  
- Ensure the default is used only when all conditions are false.  

## Constraints / Guardrails  
- Conditions must be evaluated strictly in the specified order.  
- Hotel mappings are instance-specific and must not be conflated across skills.  
- The default hotel is used only when no conditions are met.  

## Output  
- A standardized framework that decomposes into instance-specific skills implementing condition-to-hotel mappings, ensuring consistent hotel selection across scenarios.
