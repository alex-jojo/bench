---
name: HT-ht11-abstract-decision-tree
description: |
  **Hotel Selection Decision Framework**
---

# Hotel Selection Decision Framework  

## Purpose  
Evaluate sequential conditions (a, b, c, d, e, f) in a predefined order to determine the appropriate contract hotel for a business trip, with fallback to a default option if no conditions are met.  

## When to Use  
When selecting a contract hotel based on the lead guest's travel context, including arrival time, meeting schedule, intercity travel method, visit status, stay duration, and group size.  

## Inputs / Expected Context  
- Task itinerary with check-in date, arrival time, meeting schedule, intercity travel details, stay duration, and group size.  
- Predefined conditions (a, b, c, d, e, f) and their logical mappings to hotels.  

## Workflow  
1. **Evaluate conditions in order**: Check each condition (a, b, c, d, e, f) sequentially, where each condition may involve combinations of facts (e.g., a AND e, d AND b).  
2. **Select first true condition**: The first condition that evaluates to true determines the hotel selection.  
3. **Fallback to default**: If all conditions are false, apply the default hotel (Qinglan Hotel).  

## Verification  
- Confirm that the selected hotel aligns with the first true condition in the evaluation order.  
- Ensure that the default hotel is applied only when all conditions are explicitly false.  

## Constraints / Guardrails  
- Conditions must be evaluated in the predefined order; later conditions do not override earlier ones.  
- Each condition maps to a specific hotel (e.g., a → Hechuan, d → Yunbo, b AND c → Hechuan).  
- The default (Qinglan Hotel) is used only when no conditions are met.  

## Output  
A contract hotel selected based on the first true condition or the default option.
