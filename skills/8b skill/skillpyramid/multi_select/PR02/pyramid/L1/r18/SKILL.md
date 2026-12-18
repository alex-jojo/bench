---
name: check-applicability-rules
description: |
  Determines check applicability by reusing attribute-based conditions for supplier applications
---

# Check Applicability Rules

## Purpose
Evaluate which checks are applicable for a supplier application using predefined attribute conditions.

## When to Use
When assessing a supplier application with attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID to evaluate applicability for

## Workflow
[reuse skill: attribute-based-check-conditions | when: attribute combinations | provides: check applicability conditions]

1. **Evaluate Applicability Conditions**  
   - Use attribute-based-check-conditions to determine if the check should be applied based on attribute combinations.

2. **Inspect Applicable Checks**  
   - For each check with a positive applicability result, perform the inspection as per the review protocol.

3. **Compile Findings**  
   - Aggregate findings, evidence IDs, and decision (approve/request_changes) into a report.

## Verification
- Confirm all checks are evaluated against their defined attribute conditions.
- Validate that each check depends on at most two attributes.

## Constraints / Guardrails
- **Always inspect** checks with unconditional applicability (e.g., Check A).
- **Complete all checks** even if defects are found.
- Must be used as a higher-level skill that delegates to the lower-level attribute-based-check-conditions.

## Output
- Report with applicable checks, findings, evidence IDs, and decision (`approve` or `request_changes`).
