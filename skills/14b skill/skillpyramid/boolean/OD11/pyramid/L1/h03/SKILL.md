---
name: OD-od11-h03
description: |
  Evaluate promotion eligibility for instance H03 using shared condition evaluation
---

# Promotion Evaluation for Instance H03

## Purpose  
Determine the applicable promotion for a customer with specific order facts (a=true, f=true, b=false, c=false, d=false, e=false) by reusing standardized condition evaluation logic.

## When to Use  
When processing an order where:  
- The customer has placed their first order (a=true)  
- The order was placed on a weekend (f=true)  
- The customer is not a "Member" (b=false)  
- No app channel usage (c=false), subtotal <200 (d=false), or store-brand items (e=false)  

## Inputs / Expected Context  
- Boolean facts: a=true, b=false, c=false, d=false, e=false, f=true  
- Access to the `promotion-condition-evaluation` skill for standardized logic  

## Workflow  
1. [reuse skill: promotion-condition-evaluation | when: fact evaluation needed | provides: promotion label]  
   - Pass facts: a=true, b=false, c=false, d=false, e=false, f=true  
   - Receive promotion label as output  
2. Apply the returned promotion label to the order  

## Verification  
Confirm the promotion label matches the result of evaluating:  
- Condition 1: `a` (true) → triggers first and applies its associated promotion  
- Condition 2: `c AND d` (false)  
- Condition 3: `f AND b` (false)  
- Default: "No promotion"  

## Constraints / Guardrails  
- Must ensure `promotion-condition-evaluation` is called with exact fact values  
- Cannot assume condition order changes from the standardized logic  
- Must handle "No promotion" as fallback if all conditions fail  

## Output  
The determined promotion label ("No promotion" in this case) based on standardized evaluation logic
