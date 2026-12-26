---
name: hotel-selection-hierarchical-evaluation
description: |
  A structured framework for selecting a contract hotel by sequentially evaluating predefined conditions with ordered priority, delegating to specific condition-mapping skills.
---

# Hotel Selection Hierarchical Evaluation Framework  

## Purpose  
Provide a high-level schema for selecting a contract hotel by evaluating conditions in a strict hierarchical order (a > b > c > d > e > f), leveraging specific condition-to-hotel mappings defined in lower-level skills.  

## When to Use  
When determining the appropriate contract hotel for a business trip, based on a predefined set of conditions (a-f) evaluated in a specific sequence.  

## Inputs / Expected Context  
- A business trip itinerary with details about the lead guest's travel (arrival time, intercity transport, stay duration, etc.).  
- A set of condition-specific skills (e.g., HT-ht05-h02 for condition **a**, HT-ht05-h12 for condition **b**, HT-ht05-h05 for **b AND c**, etc.).  

## Workflow  
1. **Sequential Condition Evaluation**: Evaluate conditions in the order **a > b > c > d > e > f**.  
2. **Condition-to-Hotel Mapping**: For each condition, use the corresponding lower-level skill to determine the hotel selection:  
   - [reuse skill: HT-ht05-h02 | when: condition **a** is true | provides: hotel selection for early morning meeting]  
   - [reuse skill: HT-ht05-h12 | when: condition **b** is true | provides: hotel selection for train arrival]  
   - [reuse skill: HT-ht05-h05 | when: **b AND c** is true | provides: hotel selection for train + 3+ nights]  
   - [reuse skill: HT-ht05-h17 | when: condition **a** is true | provides: hotel selection for early meeting]  
   - [reuse skill: HT-ht05-h10 | when: **c AND d** is true | provides: hotel selection for 3+ nights + late arrival]  
   - [reuse skill: HT-ht05-h19 | when: **e AND NOT c** is true | provides: hotel selection for first visit + <3 nights]  
3. **Default Handling**: If no conditions are true, apply the default hotel selection (Songting Hotel).  

## Verification  
Ensure the selected hotel corresponds to the first true condition in the evaluation order, or the default if all conditions are false. Confirm adherence to the ordered evaluation sequence and correct use of condition-specific skills.  

## Constraints / Guardrails  
- Conditions must be evaluated strictly in the predefined order (a > b > c > d > e > f).  
- Each condition-specific skill must be applied only when its corresponding condition is the first true condition in the hierarchy.  
- The default hotel (Songting Hotel) is used only when all conditions are false.  

## Output  
A contract hotel (Songting, Yunbo, Hechuan, or Qinglan) selected based on the first true condition in the hierarchical evaluation order, or the default if no conditions apply.
