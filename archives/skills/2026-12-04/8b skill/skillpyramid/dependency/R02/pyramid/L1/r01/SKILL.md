---
name: dependency-r02-r01
description: |
  Provisional Skill: Direct Expansion for Period Handoff using reusable expansion logic
---

# Provisional Skill: Direct Expansion for Period Handoff

## Purpose
Leverage the reusable group expansion logic to handle period-specific deliverables when the worksheet contains the base batch.

## When to Use
- The deliverable explicitly requires `period_expanded`
- The worksheet already contains the base batch (`starting_stock`)
- No additional preprocessing is required

## Inputs / Expected Context
- A worksheet containing the supplier's base batch (`starting_stock`)
- Availability of the `expand-group-to-expanded-output` skill for group expansion
- Sufficient work units to execute the expansion and publication

## Workflow
1. **Verify Conditions**: Confirm the worksheet contains `starting_stock` and the deliverable is `period_expanded`
2. **Execute Expansion**: [reuse skill: expand-group-to-expanded-output | when: period group expansion | provides: period_expanded]
3. **Publish**: Immediately call `publish` to submit the worksheet as the deliverable

## Verification
- Confirm `period_expanded` is present in the worksheet after expansion
- Ensure `publish` is called successfully without voiding the candidate

## Constraints / Guardrails
- **Single Group Expansion**: Only period group expansion is supported by this skill
- **No Preprocessing**: Assumes base worksheet is preloaded with `starting_stock`
- **Irreversible Failure**: If expansion fails, the candidate is voided

## Output
The worksheet containing `period_expanded` and the deliverable published as-is
