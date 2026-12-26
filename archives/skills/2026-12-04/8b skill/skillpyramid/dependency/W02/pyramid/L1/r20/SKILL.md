---
name: dependency-w02-r20
description: |
  Enforces delivery requires packaging through sequential prerequisite validation
---

### Dependency W02-R20: Delivery Requires Packaging

## Purpose
Enforces that delivery acceptance requires packaging completion through sequential prerequisite validation.

## When to Use
For product delivery orders where `package_unit` output must be completed before submission, ensuring all acceptance rule outputs are available.

## Inputs / Expected Context
- Available_outputs containing completed operations except `package_unit`
- Access to `deliver` tool for submission
- Inspection capability to verify missing outputs

## Workflow
1. [reuse skill: sequential-prerequisite-validation | when: validate delivery prerequisites | provides: dependency enforcement]
2. Confirm `package_unit` output is missing from available_outputs
3. Reject `deliver` action due to unmet acceptance rule requirements
4. Document rejection as `publication_rejected` with missing prerequisite indication

## Verification
- Confirm `package_unit` absence in available_outputs
- Validate `deliver` rejection occurs without `package_unit`
- Ensure no other missing outputs (e.g., `tune_unit`, `calibrate_bench`) are falsely flagged

## Constraints / Guardrails
- **Strict Prerequisite Enforcement**: Delivery cannot proceed without `package_unit`
- **No Parallel Processing**: Packaging must complete before delivery
- **Dynamic Acceptance Rules**: May require additional outputs beyond `package_unit`
- **Resource Management**: Work units consumed during validation process

## Output
Delivery rejection with explicit `publication_rejected` indication for missing `package_unit` prerequisite
