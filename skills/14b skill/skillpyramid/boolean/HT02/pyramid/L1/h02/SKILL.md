---
name: HT-ht02-h02
description: |
  **Provisional Skill for Instance H02** with delegated condition evaluation to core logic
---

# Provisional Skill for Instance H02

## Purpose  
Determine the correct contract hotel for instance H02 by delegating condition evaluation to core logic and applying instance-specific hotel mappings with Qinglan Hotel exclusion for condition **a**.

## When to Use  
When assessing a business trip itinerary for instance H02, specifically when condition **a** (meeting starts strictly before 09:00 on the morning after check-in) requires Qinglan Hotel to be excluded.

## Inputs / Expected Context  
- Boolean status of conditions a through f  
- Predefined hotel mappings for this instance (managed by this skill)  
- [reuse skill: core-condition-evaluation-logic | when: condition evaluation needed | provides: first true condition identification]

## Workflow  
1. [reuse skill: core-condition-evaluation-logic | when: condition evaluation needed | provides: first true condition identification]  
2. If the evaluation returns condition **a** as true, apply the instance-specific rule to exclude Qinglan Hotel.  
3. For other conditions (b, c, d, e, f), use the default hotel mappings defined in this skill (currently unresolved for this instance).  

## Verification  
Confirm that the core condition evaluation logic was reused correctly and that Qinglan Hotel is excluded when condition **a** is true, as observed in trajectory H02.

## Constraints / Guardrails  
- Condition **a** must override all other conditions when true, per instance-specific rules.  
- Hotel mappings for conditions other than **a** remain unresolved and require further data.  

## Output  
The name of the hotel determined by the evaluation logic, with Qinglan Hotel explicitly excluded when condition **a** is true.
