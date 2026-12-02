---
name: dependency-r02-r18
description: |
  Ensure account_expanded is generated via reusable expansion skill before publication
---

# Dependency R02 R18: Account Expansion Requirement

## Purpose
Verify that `account_expanded` is generated using the standardized expansion skill before publication.

## When to Use
- The deliverable explicitly requires `account_expanded`
- The worksheet contains the base batch (`starting_stock`)
- No additional preprocessing is required

## Inputs / Expected Context
- Worksheet with `starting_stock` and available outputs
- Explicit requirement for `account_expanded` in the deliverable
- Sufficient work units to execute expansion and publish

## Workflow
1. **Check Availability**: Verify `account_expanded` is not already present in available_outputs
2. **Execute Expansion**: [reuse skill: expand-group-to-expanded-output | when: account_expanded required | provides: expand account group]
3. **Publish**: Confirm `account_expanded` is present before calling `publish`

## Verification
- Confirm `account_expanded` appears in available_outputs after expansion
- Ensure `publish` completes successfully with the expanded output

## Constraints / Guardrails
- **Single Group Expansion**: Only account group may be expanded through this skill
- **No Preprocessing**: Assumes base worksheet is preloaded and no indexing/mapping needed
- **Irreversible Failure**: If expansion fails, candidate is voided and task ends

## Output
Worksheet containing `account_expanded` and published deliverable
