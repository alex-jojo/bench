---
name: ordered-condition-promotion-evaluation
description: |
  Higher-level pattern for evaluating ordered conditions to apply the first matching promotion based on fact combinations.
---

# Ordered Condition Promotion Evaluation  

## Purpose  
Evaluate a sequence of ordered conditions (each defined by specific fact combinations) to determine the first applicable promotion, defaulting to "No promotion" if none apply.  

## When to Use  
When determining which promotion (e.g., "CNY 20 off," "Free shipping," "Double points") applies based on a structured evaluation of fact combinations (a-f) in a predefined order.  

## Inputs / Expected Context  
- A set of six binary facts (a-f) representing order attributes.  
- A predefined list of three ordered conditions, each defined by one or more fact combinations (e.g., `a AND b`, `c AND f`, `d AND e`).  
- A mapping of conditions to promotions (e.g., first condition → "CNY 20 off").  

## Workflow  
1. Evaluate the first condition in the ordered list.  
   - If true, apply the corresponding promotion and stop further evaluation.  
2. If the first condition is false, evaluate the second condition.  
   - If true, apply the corresponding promotion and stop further evaluation.  
3. If the second condition is false, evaluate the third condition.  
   - If true, apply the corresponding promotion and stop further evaluation.  
4. If all three conditions are false, apply the default promotion ("No promotion").  

## Verification  
Confirm that the first true condition was applied, or that the default was used if all conditions were false.  

## Constraints / Guardrails  
- Conditions must be evaluated in the exact predefined order.  
- The default ("No promotion") is only used if all three conditions are explicitly false.  
- Fact combinations must be mutually exclusive or prioritized to avoid conflicts.  

## Output  
The first applicable promotion label (e.g., "CNY 20 off," "Free shipping," "Double points") or "No promotion" if none apply.
