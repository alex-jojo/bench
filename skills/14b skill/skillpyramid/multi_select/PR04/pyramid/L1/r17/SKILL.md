---
name: multi-select-pr04-r17
description: |
  Provisional Skill for Supplier Application Review with Reused Applicability Logic
---

# Provisional Skill for Supplier Application Review

## Purpose
Review supplier applications by inspecting checks determined through attribute-based applicability rules, then submitting findings with appropriate decisions.

## When to Use
When processing a supplier application and needing to determine which checks to inspect based on public attributes, then executing inspections and reporting results.

## Inputs / Expected Context
- Application ID
- Public attributes: settlement_channel, data_access, onsite_service, supplier_tier, settlement_region
- Inspection tool access

## Workflow
1. **Determine applicable checks**:
   [reuse skill: determine-check-applicability-based-on-attributes | when: before inspecting checks | provides: list of check IDs to inspect]

2. **Inspect checks**:
   - For each check in the determined list, use `inspect(application_id, check_id)` to verify applicability and gather findings.
   - Reserve calls for inspection and submission (max 12 calls).

3. **Submit report**:
   - Include all inspected checks with their findings and evidence IDs.
   - Use `request_changes` if any finding is defective.
   - Submit via `submit_report(application_id, report)`.

## Verification
- Confirm that the shared skill correctly identifies checks to inspect based on attributes.
- Validate that all required checks are included and no extraneous checks are added.
- Ensure that unresolved conditions for Check A and B are documented and not assumed.

## Constraints / Guardrails
- Does not handle check-specific inspection logic, only review workflow orchestration.
- Tentative rules for Check A and B applicability require further validation.
- Must adhere to the 12-call budget limit, prioritizing inspections and submission.

## Output
A report containing findings for all applicable checks, with a decision to approve or request changes based on inspection results.
