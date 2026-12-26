---
name: multi-select-pr04-r15
description: |
  Provisional Skill for Supplier Review Policy with Applicability Determination
---

# Provisional Skill for Supplier Review Policy

## Purpose
Apply supplier review checks based on public attributes, using a reusable applicability determination system

## When to Use
When reviewing supplier applications with known public attributes (settlement_channel, data_access, etc.)

## Inputs / Expected Context
- Application's public attributes: settlement_channel, data_access, onsite_service, supplier_tier, settlement_region
- Supplier application data for inspection

## Workflow
1. [reuse skill: determine-check-applicability-based-on-attributes | when: before inspecting checks | provides: list of applicable check IDs]
2. For each applicable check identified by the shared skill:
   - Execute inspect(application_id, check_id)
   - Record findings and evidence IDs
3. Compile results into a report:
   - Include all applicable checks with their findings
   - Use `approve` if all findings are consistent, otherwise `request_changes`

## Verification
- Confirm shared skill correctly maps attributes to checks (C: direct settlement, E: personal data access, F: onsite service, B: premium tier)
- Validate that unresolved conditions (A, D) are handled appropriately through shared skill's tentative rules
- Ensure all trajectory R15 observations (C and E applicability) are preserved

## Constraints / Guardrails
- Shared skill's tentative rules for Check A and B require further validation
- Does not handle check-specific inspection logic, only applicability determination
- Must maintain trajectory R15 validation results for C and E

## Output
Report with findings for all applicable checks, including evidence IDs and final decision (approve/request_changes)

## Citations
- Trajectory R15, steps 1–4: Confirmed rules for C and E through shared skill
- Trajectory R15, steps 3 and 2: Unresolved conditions for A and B handled via shared skill's tentative rules
