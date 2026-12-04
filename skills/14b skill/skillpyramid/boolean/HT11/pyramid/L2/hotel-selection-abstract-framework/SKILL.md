---
name: hotel-selection-abstract-framework
description: |
  Evaluate sequential conditions (a-f) in order to select a contract hotel, using the first true condition's mapping or default to Qinglan Hotel if all conditions are false.
---

# Hotel Selection Abstract Framework  

## Purpose  
Define a reusable decision process for selecting a contract hotel by sequentially evaluating six conditions (a-f) and applying the first matching hotel mapping, with Qinglan Hotel as the fallback.  

## When to Use  
When determining the appropriate contract hotel for a business trip based on the lead guest's travel context, including arrival time, meeting schedule, intercity travel method, visit status, stay duration, and group size.  

## Inputs / Expected Context  
- Task itinerary with check-in date, arrival time, meeting schedule, intercity travel details, stay duration, and group size.  
- Predefined condition mappings (e.g., condition a → Hechuan Hotel, condition d → Yunbo Hotel) stored in lower-level skills.  

## Workflow  
1. **Evaluate conditions in order**: Check conditions (a, b, c, d, e, f) sequentially, using lower-level skills to determine truth values and associated hotel mappings.  
2. **Select first true condition**: Apply the hotel mapped to the first condition that evaluates to true.  
3. **Fallback to default**: If all conditions are false, apply the default hotel (Qinglan Hotel).  

## Verification  
- Confirm that the selected hotel matches the first true condition's mapping as defined in lower-level skills.  
- Ensure the default hotel (Qinglan) is used only when all conditions explicitly evaluate to false.  

## Constraints / Guardrails  
- Conditions must be evaluated in the predefined order (a → f).  
- Lower-level skills define specific condition-hotel mappings (e.g., a → Hechuan, d → Yunbo, b AND c → Hechuan).  
- The default (Qinglan Hotel) is used only when no conditions are met.  

## Output  
A contract hotel selected based on the first true condition's mapping or the default option (Qinglan Hotel).
