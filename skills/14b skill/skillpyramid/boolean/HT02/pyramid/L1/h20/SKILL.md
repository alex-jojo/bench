---
name: HT-ht02-h20
description: |
  **Skill:**
---

Maps condition **a** (meeting starts before 09:00) to **Songting Hotel** via shared evaluation logic

# HT-ht02-h20

## Purpose  
Define hotel mapping for condition **a** (meeting starts strictly before 09:00 on the morning after check-in) using the shared evaluation framework.

## When to Use  
When condition **a** is true and no higher-priority conditions (a-f) have been evaluated previously.

## Inputs / Expected Context  
- Boolean status of condition **a**  
- Hotel mapping rule: condition **a** → **Songting Hotel**  

## Workflow  
1. [reuse skill: core-condition-evaluation-logic | when: need to determine first true condition | provides: name of first true condition]  
2. If the result from the core logic is **a**, select **Songting Hotel** based on this skill's configuration.  

## Verification  
Confirm that the core evaluation framework was triggered and that **Songting Hotel** was selected when **a** was the first true condition, with no prior conditions evaluated.

## Constraints / Guardrails  
- Only applicable when **a** is the first true condition in the sequence.  
- Does not define hotel mappings for conditions **b**-**f** (see other skills for those mappings).  

## Output  
**Songting Hotel** when **a** is the first true condition in the evaluation sequence.
