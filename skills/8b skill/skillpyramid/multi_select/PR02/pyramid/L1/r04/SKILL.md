---
name: supplier-check-applicability-rules
description: |
  Determines applicable checks based on supplier application attributes using shared condition logic
---

# Supplier Check Applicability Rules

## Purpose
Identify which checks to apply based on supplier attributes like settlement method, data access, and service type using shared condition logic.

## When to Use
When reviewing a supplier application with attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID to evaluate applicability for
- Shared attribute conditions from attribute-based-check-conditions

## Workflow
[reuse skill: attribute-based-check-conditions | when: attribute combinations | provides: check applicability conditions]

1. Evaluate check applicability by matching attributes to predefined conditions
2. Inspect all applicable checks as defined by the shared conditions
3. Compile findings and evidence IDs for the report

## Verification
- Confirm all checks are evaluated against their defined attribute conditions.
- Validate that each check depends on at most two attributes.

## Constraints / Guardrails
- Each check depends on **at most two attributes**.
- **Always evaluate** checks with unconditional applicability (e.g., Check A).
- **Must use shared conditions** from attribute-based-check-conditions as the atomic rule source.

## Output
- Report with applicable checks, findings, evidence IDs, and decision (`approve` or `request_changes`)
