---
name: multi-select-pr11-r05
description: |
  Supplier Application Review Rules with Applicability Delegation
---

# Supplier Application Review Rules with Applicability Delegation

## Purpose
Evaluate check applicability for supplier applications using attribute-based logic from a shared skill.

## When to Use
- When determining which checks (A-F) to inspect for a supplier application
- When attributes like settlement_channel, data_access, or onsite_service are present

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID (A-F) to evaluate

## Workflow
1. **Applicability Evaluation**: [reuse skill: check-applicability-attribute-combinations | when: evaluating check applicability | provides: attribute-based applicability decisions]
2. **Inspection**: For each applicable check:
   - Call `inspect(application_id, check_id)`
   - Record findings and evidence IDs from successful inspections
3. **Report Submission**: 
   - Include all applicable checks with their findings and evidence IDs
   - Use `request_changes` if any finding is defective; otherwise, approve
4. **Policy Compliance**: Ensure each check depends on at most two public attributes as defined in the shared skill

## Verification
- Confirm all checks are evaluated through the shared skill's attribute logic
- Validate that reward statuses (1 or 0) align with observed attribute combinations
- Ensure defective findings trigger `request_changes`

## Constraints / Guardrails
- No check may bypass the shared skill's applicability logic
- Rules are fixed across applications
- Only attribute dependencies documented in the shared skill are used

## Output
- Applicable check IDs with reward status (1 or 0)
- Evidence IDs from successful inspections
- Final decision: approve or request_changes
