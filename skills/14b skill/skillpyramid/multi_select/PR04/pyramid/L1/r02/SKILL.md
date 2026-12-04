---
name: multi-select-pr04-r02
description: |
  Provisional Skill for Supplier Review Policy with Reused Applicability Logic
---

# Provisional Skill for Supplier Review Policy

## Purpose
Apply supplier review checks based on public attributes using a reusable applicability determination system.

## When to Use
When reviewing supplier applications and needing to determine which checks are required based on public attributes.

## Inputs / Expected Context
- Application's public attributes: settlement_channel, data_access, onsite_service, supplier_tier, settlement_region
- Supplier application ID

## Workflow
1. **Determine applicable checks** using the shared capability [reuse skill: determine-check-applicability-based-on-attributes | when: attribute evaluation | provides: check applicability list]
2. **Inspect each applicable check** using the `inspect` tool, collecting findings and evidence IDs
3. **Submit report** with all applicable checks, their findings, and evidence IDs:
   - If any check has a defective finding, submit `request_changes`
   - Otherwise, submit `approve`

## Verification
- Confirm that the shared skill correctly identifies applicable checks based on public attributes
- Validate that all required checks are inspected and reported
- Ensure that defective findings trigger `request_changes` as required

## Constraints / Guardrails
- Does not handle check-specific inspection logic, only workflow orchestration
- Relies on the shared skill for accurate applicability determination
- Must handle cases where checks may have unresolved conditions

## Output
Supplier review report with findings, evidence IDs, and approval status
