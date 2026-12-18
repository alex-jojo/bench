---
name: multi-select-ol02-r17
description: |
  Relocation Support and Equipment Handover Requirements with delegated appointment and remote access rules
---

**Provisional Skill: Relocation Support and Equipment Handover Requirements**  
- **Supported Rule**: If `support_requested` is true, section **e** ("Relocation support") is required. If `company_equipment` is true, section **d** ("Equipment handover") is required.  
- **Applicability**: The trajectory’s failure (task_success: false) indicates **e** and **d** were omitted, despite `support_requested` and `company_equipment` being true. The reward for adding **c** ("Training schedule") was 0, confirming it is not required when `cohort_training` is false.  
- **Unresolved Alternatives**: Section **x** ("Referral award") and **y** ("Anniversary benefit") were added without clear policy justification. These may be irrelevant or context-dependent.  
- **Trajectory Evidence**: Steps 1–3 added **a**, **x**, **f** (with rewards), but **e** and **d** were missing. The final submission included **a**, **x**, **f**, **c**, **y** (reward: 0), showing **e** and **d** were critical but untested.  

**Citation**: Trajectory IDs R17, steps 1–6; observations for **e** and **d** were untested, while **c** was excluded per policy.

[reuse skill: appointment-remote-access | when: cross_city_move = true or normally_remote = true | provides: mandatory sections "a" and "f"]

## Purpose
Identifies mandatory sections "a" and "f" using employee attributes while handling relocation and equipment requirements

## When to Use
- When determining sections for relocation support and equipment handover workflows

## Inputs / Expected Context
- `cross_city_move` (boolean)
- `normally_remote` (boolean)
- `support_requested` (boolean)
- `company_equipment` (boolean)
- `cohort_training` (boolean)

## Workflow
1. [reuse skill: appointment-remote-access | when: cross_city_move = true or normally_remote = true | provides: mandatory sections "a" and "f"]
2. If `support_requested` is true, add "e" (Relocation support)
3. If `company_equipment` is true, add "d" (Equipment handover)
4. If `cohort_training` is true, add "c" (Training schedule)
5. Add "x" (Referral award) and "y" (Anniversary benefit) as optional benefits

## Verification
Confirm "a" is present when cross_city_move is true
Confirm "f" is present when normally_remote is true
Ensure "e" and "d" are added when their conditions are met
Verify "c" is only added when cohort_training is true

## Constraints / Guardrails
- Only applies to relocation and equipment workflows
- Does not handle conditional requirements for other sections
- Must be used in conjunction with other section rules

## Output
Set containing "a" and/or "f" based on attribute values, plus "e", "d", "c", "x", and "y" as applicable
