---
name: HT-ht03-h06
description: |
  **Skill:**
---

Applies condition-specific hotel selection rules, prioritizing avoidance of *Hechuan Hotel* for condition **a** while reusing standardized condition evaluation logic.

# Hotel Selection with Condition-Specific Constraints

## Purpose  
Select the appropriate hotel by evaluating conditions a-f in sequence, with a specific rule to exclude *Hechuan Hotel* when condition **a** is true.

## When to Use  
When processing trips with an early meeting (condition **a**) after check-in, requiring exclusion of *Hechuan Hotel* despite standard evaluation logic.

## Inputs / Expected Context  
- Business trip itinerary with explicit condition values (a-f).  
- Access to the shared condition-evaluation-for-hotel-selection skill.  

## Workflow  
1. [reuse skill: condition-evaluation-for-hotel-selection | when: evaluating conditions a-f | provides: hotel selection based on first true condition]  
2. If the evaluation result is *Hechuan Hotel* and condition **a** is true, override the selection to avoid *Hechuan Hotel* (e.g., select *Yunbo*, *Songting*, or *Qinglan*).  
3. Confirm the correct hotel for **a** using additional data if the mapping is unresolved.  

## Verification  
- Ensure the shared evaluation logic was applied in order (a → b → c → d → e → f).  
- Validate that *Hechuan Hotel* is excluded when **a** is true, even if the shared logic would otherwise select it.  

## Constraints / Guardrails  
- The exclusion of *Hechuan Hotel* for **a** takes precedence over the shared evaluation's default mapping.  
- The exact alternative hotel for **a** remains unresolved and requires further validation.  

## Output  
The hotel selected via standard evaluation, with *Hechuan Hotel* excluded if condition **a** is true.
