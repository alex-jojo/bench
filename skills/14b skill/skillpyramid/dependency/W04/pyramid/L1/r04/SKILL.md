---
name: dependency-w04-r04
description: |
  Activate joint and shape joint using core-processing outputs to produce product-solis.
---

# Activate-and-Shape Joint Workflow

## Purpose
Produce product-solis by activating and shaping the joint, leveraging core-processing as a prerequisite to provide `output:form_core` and `output:treat_core`.

## When to Use
When core-processing has been completed (provides `output:form_core` and `output:treat_core`), and joint activation/shaping is required to meet product-solis acceptance rules.

## Inputs / Expected Context
- Starting stock with core-processing completed (provides `output:form_core` and `output:treat_core`) 
- No prior execution of `activate_joint` or `shape_joint`

## Workflow
[reuse skill: core-processing | when: core-processing completed | provides: form_core and treat_core]
1. Execute `activate_joint` to produce `output:activate_joint`
2. Execute `shape_joint` to produce `output:shape_joint`

## Verification
- Confirm `output:activate_joint` and `output:shape_joint` are present in available_outputs
- Ensure no repeated processing attempts (would scrap workpiece)
- Validate that core-processing was completed prior to this workflow

## Constraints / Guardrails
- Repeating `activate_joint` or `shape_joint` after success will permanently scrap the workpiece
- Must ensure core-processing is completed before executing this workflow
- Cannot be used as standalone product outputs; only as prerequisites for product-solis acceptance

## Output
- `output:activate_joint`
- `output:shape_joint`
