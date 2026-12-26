---
name: OD-od06-h10
description: |
  **Skill for Instance H10 with shared condition evaluation**
---

# Evaluate Weekend Order Promotion with Shared Condition Logic

## Purpose  
Apply promotion logic for weekend orders using a reusable condition evaluation framework

## When to Use  
- When evaluating promotions for orders placed on weekends (f = true)  
- When the customer is a member (b = true) and used the app (c = true)  
- When verifying if subtotal (d) and store-brand items (e) meet promotion requirements  

## Inputs / Expected Context  
- Boolean flags for the six facts (a-f)  
- Default promotion label "No promotion"  

## Workflow  
1. [reuse skill: evaluate-ordered-conditions-with-priority-hierarchy | when: evaluating promotion conditions | provides: promotion label based on condition hierarchy]  
   - Pass the six facts (a-f)  
   - Define three ordered conditions:  
     1. "f" → "Free shipping"  
     2. "b AND c AND e" → "Double points"  
     3. "a AND d AND e" → "CNY 20 off"  
   - Use default "No promotion" if all conditions fail  

## Verification  
Confirm the applied promotion matches the first true condition in the defined hierarchy or the default  

## Constraints / Guardrails  
- Conditions must be evaluated in strict priority order  
- Weekend condition (f) takes precedence over member/app combinations  
- Subtotal (d) and store-brand (e) checks are only evaluated if higher-priority conditions fail  

## Output  
Promotion label ("Free shipping", "Double points", "CNY 20 off", or "No promotion") based on condition evaluation
