---
name: supplier-review-check-applicability
description: |
  Determine which supplier application checks are required based on public attributes and submit findings.
---

# Supplier Review Check Applicability Based on Public Attributes

## Purpose
Identify which supplier application checks (A-F) are required based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submit findings with evidence.

## When to Use
When reviewing a supplier application to determine which checks are required for compliance, based on the application's public attributes.

## Inputs / Expected Context
- Application ID
- Public attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Inspection tool access for checks A-F

## Workflow
1. **Identify Public Attributes**: Extract the application's settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.
2. **Map Checks to Attributes**: Use predefined rules to determine which checks are required based on the attributes (e.g., Check C applies when settlement_channel is direct).
3. **Inspect Required Checks**: For each applicable check, call `inspect(application_id, check_id)` to retrieve findings and evidence IDs.
4. **Submit Report**: Compile findings and evidence IDs for all applicable checks. If any finding is defective, submit `request_changes`; otherwise, submit `approve`.

## Verification
- Confirm that each check is a Boolean function of at most two public attributes.
- Ensure all applicable checks are inspected and included in the report.
- Verify that findings are consistent or flagged as defective.

## Constraints / Guardrails
- Each check is a Boolean function of at most two public attributes.
- Checks are independent and may be inspected in any order.
- A defective finding requires `request_changes`, even if other checks are consistent.

## Output
- Report object with an array of checks (each with check_id, finding, and evidence_id) and a decision (`approve` or `request_changes`).
