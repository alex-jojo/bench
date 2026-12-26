---
name: evaluate-conditions-for-hotel-selection
description: |
  Evaluates conditions a→f in priority order and selects the hotel mapped to the first true condition
---

# Evaluate Conditions for Hotel Selection  

## Purpose  
Delegate sequential condition evaluation to the core logic and select the hotel associated with the first true condition in the evaluation sequence.  

## When to Use  
When determining the contract hotel based on a business trip itinerary requiring condition-based selection logic.  

## Inputs / Expected Context  
- Boolean status of conditions a through f (meeting time, intercity transport mode, consecutive nights, arrival time, first visit, group size)  
- Hotel mappings for each condition (managed by higher-level skills)  

## Workflow  
[reuse skill: core-condition-evaluation-logic | when: sequential condition check | provides: first true condition identifier]  
1. Use the core-condition-evaluation-logic to evaluate conditions a→b→c→d→e→f in strict sequence.  
2. Retrieve the hotel associated with the first true condition from predefined mappings.  

## Verification  
Confirm conditions were evaluated in strict order (a→b→c→d→e→f) and the hotel corresponds to the first true condition's mapping.  

## Constraints / Guardrails  
- Must use core-condition-evaluation-logic for condition sequence evaluation  
- Hotel mappings must be defined in higher-level skills  
- Default hotel logic must be explicitly defined in higher-level rules  

## Output  
The name of the hotel corresponding to the first true condition in the evaluation sequence.
