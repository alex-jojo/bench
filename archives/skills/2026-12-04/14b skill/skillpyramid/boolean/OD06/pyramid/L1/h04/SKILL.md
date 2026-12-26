---
name: OD-od06-h04
description: |
  Determine promotion for first-order app customer with app placement but no store-brand items or sufficient subtotal
---

# Evaluate Promotion for First-Order App Customer

## Purpose  
Apply the correct promotion for a first-time app customer with insufficient subtotal and no store-brand items by leveraging the shared condition evaluation framework

## When to Use  
- When evaluating a customer's first order (a = true) placed via app (c = true) with subtotal < CNY 200 (d = false) and no store-brand items (e = false)  
- When no promotion conditions are met and default "No promotion" is required  

## Inputs / Expected Context  
- Boolean flags for facts: a = true, c = true, d = false, e = false, b = false, f = false  
- Three ordered promotion conditions (defined externally)  
- Default promotion label: "No promotion"  

## Workflow  
1. [reuse skill: evaluate-ordered-conditions-with-priority-hierarchy | when: checking promotion eligibility | provides: promotion label]  
   - Pass the six facts (a-f)  
   - Pass the three ordered promotion conditions (as defined for this scenario)  
   - Use the shared framework to determine the first applicable promotion or default  

## Verification  
Confirm the shared evaluation framework correctly identified that none of the three conditions were met, resulting in the default "No promotion"  

## Constraints / Guardrails  
- Assumes the three promotion conditions are defined externally and include checks for (a AND d AND e), (b AND d AND e), and (c AND e)  
- Requires the shared framework to handle condition prioritization and default application  

## Output  
The promotion label "No promotion" as determined by the shared evaluation framework
