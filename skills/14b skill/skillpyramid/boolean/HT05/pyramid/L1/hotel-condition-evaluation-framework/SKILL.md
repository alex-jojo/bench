---
name: hotel-condition-evaluation-framework
description: |
  A structured framework for selecting a contract hotel based on hierarchical condition evaluation.
---

# Hotel Condition Evaluation Framework  

## Purpose  
Evaluate ordered conditions to determine the first applicable hotel selection rule, mapping true conditions to specific hotels in a predefined order.  

## When to Use  
When selecting a contract hotel for a business trip, based on a set of predefined conditions (e.g., arrival time, travel mode, stay duration, etc.) that are evaluated sequentially.  

## Inputs / Expected Context  
- A business trip itinerary with details about the lead guest’s travel (arrival time, intercity transport, stay duration, etc.).  
- A predefined list of conditions (a, b, c, d, e, f) with explicit evaluation order.  
- A mapping of conditions to specific hotels (Songting, Yunbo, Hechuan, Qinglan).  

## Workflow  
1. Evaluate conditions in a predefined order (e.g., a → b → c → d → e → f).  
2. For each condition, determine if it is true based on the trip details.  
3. Select the first condition that is true.  
4. Map the true condition to its corresponding hotel.  
5. If no conditions are true, apply the default hotel selection.  

## Verification  
Confirm that the selected hotel corresponds to the first true condition in the evaluation order, or the default if all conditions are false.  

## Constraints / Guardrails  
- Conditions must be evaluated strictly in the predefined order.  
- Each condition must be mutually exclusive in evaluation (i.e., only the first true condition determines the hotel).  
- The mapping between conditions and hotels must be explicitly defined and consistent.  

## Output  
A contract hotel (Songting, Yunbo, Hechuan, or Qinglan) selected based on the first true condition in the evaluation hierarchy.
