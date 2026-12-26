---
name: MX-mx02-abstract-priority-logic
description: |
  **Abstract Priority Evaluation Schema**
---

# Abstract Priority Evaluation Schema  

## Purpose  
Define the shared logic for determining email priority (P0-P3) by evaluating three ordered conditions composed of six distinct facts (a-f) in sequence.  

## When to Use  
When assessing the urgency of an email based on service failure, business impact, workaround availability, deadlines, executive sender, and urgent requests.  

## Inputs / Expected Context  
- A complete email with observable facts:  
  - a = Service failure  
  - b = Business impact  
  - c = No workaround  
  - d = Deadline specified  
  - e = Executive sender  
  - f = Urgent/immediate action requested  

## Workflow  
1. **Evaluate Condition 1**: Check if any of the following are true:  
   - (a AND b AND c) → P0  
   - (a AND b) → P0 (if c is false)  
   - (e AND f) → P1/P2 (depending on other conditions)  
   - (c AND d) → P1  
   - (d AND f) → P0 (if no higher condition applies)  

2. **If Condition 1 is false**, evaluate **Condition 2**:  
   - (e AND f) → P1/P2  
   - (c AND d) → P1  
   - (f) → P2 (if no higher condition applies)  

3. **If Conditions 1 and 2 are false**, evaluate **Condition 3**:  
   - (d) → P1 (if no higher condition applies)  
   - (e) → P2 (if no higher condition applies)  

4. **If all conditions are false**, default to **P3**.  

## Verification  
- Confirm the six facts (a-f) are used exactly once across all conditions.  
- Ensure the first true condition determines the priority, overriding lower conditions.  
- Validate that the default (P3) is applied only when no conditions are met.  

## Constraints / Guardrails  
- Conditions must be evaluated in strict order (1 → 2 → 3).  
- No condition may reuse a fact already consumed in a prior condition.  
- The presence of a deadline (d) alone does not justify P1 unless paired with other urgent factors (e.g., f or c).  

## Output  
A priority label (P0-P3) determined by the first true condition in the evaluation sequence.
