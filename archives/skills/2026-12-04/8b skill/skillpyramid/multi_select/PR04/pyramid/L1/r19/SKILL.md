---
name: multi-select-pr04-r19
description: |
  Apply review rules to supplier applications with entity identity verification as a mandatory prerequisite
---

# Supplier Application Review Rules

## Purpose
Apply review rules to supplier applications, delegating entity identity verification to a specialized skill and applying conditional checks based on application attributes.

## When to Use
When reviewing supplier applications with mandatory entity identity verification as a prerequisite, followed by attribute-dependent checks.

## Inputs / Expected Context
- Application attributes: supplier_tier, settlement_channel, data_access, onsite_service
- Credential records for entity verification
- Verification results from check-entity-identity

## Workflow
1. [reuse skill: check-entity-identity | when: always required | provides: entity identity verification]
   - Verify applicant's name matches credential through inspection
   - Record finding and evidence ID from entity identity check

2. Conditional inspections:
   - Check B (Account ownership) if supplier_tier is premium
   - Check E (Data processing terms) if data_access is personal
   - Check C (Direct settlement documents) if settlement_channel is direct
   - Check D (Platform payment authorization) if settlement_channel is platform
   - Check F (Onsite staff credentials) if onsite_service is true

3. Submit report:
   - Use request_changes if any applicable check has defective findings
   - Use approve if all applicable checks pass

## Verification
Confirm entity identity verification is completed before proceeding to conditional checks. Validate that all required checks (A, B, E) are inspected and findings are resolved.

## Constraints / Guardrails
- Entity identity check (A) is mandatory for all applications
- Conditional checks (B, E, C, D, F) depend on specific attributes
- Defective material in any check requires request_changes
- Must inspect all applicable checks before submission

## Output
Report with findings from all inspected checks and final decision (approve/request_changes)
