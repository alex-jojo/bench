---
name: promotion-evaluation-system-design
description: |
  High-level abstraction of the promotion evaluation system's structured three-condition framework using six distinct customer/order facts (a-f), ensuring each fact is used exactly once across conditions.
---

# Promotion Evaluation System Design

## Purpose  
Define the overarching architectural pattern for evaluating promotions through a three-condition evaluation framework using six unique customer/order facts (a-f), ensuring sequential evaluation and exclusive fact usage.

## When to Use  
When designing or analyzing promotion rule systems that require a structured, repeatable evaluation process with non-overlapping condition logic derived from six binary facts.

## Inputs / Expected Context  
- Six binary facts:  
  a = First order  
  b = Membership status is "Member"  
  c = Order placed via app  
  d = Subtotal ≥ CNY 200  
  e = Order includes store-brand item  
  f = Order placed on weekend  

## Workflow  
1. **Define three distinct conditions** using non-overlapping combinations of the six facts (a-f), ensuring all six are used exactly once across conditions.  
2. **Sequence conditions** in priority order, with evaluation stopping at the first true condition.  
3. **Map conditions to promotions** (e.g., "Double points", "CNY 20 off", "Free shipping") or default to "No promotion" if none apply.  
4. **Instantiate** the framework into specific rule implementations (e.g., OD-od04-h01 to h20) by defining fact combinations and promotion mappings.

## Verification  
Confirm that:  
- All six facts are used exactly once across conditions.  
- Conditions are evaluated in the defined order.  
- The first true condition or default promotion is applied correctly.

## Constraints / Guardrails  
- **Exclusive fact usage**: No repetition or omission of facts across conditions.  
- **Ordered evaluation**: The sequence determines outcome.  
- **No overlapping logic**: Each condition must use distinct fact combinations.  

## Output  
A reusable promotion evaluation system architecture that can be instantiated into specific rule-based promotions through lower-level skills (e.g., OD-od04-h01 to h20).
