---
name: multi-select-pr02-r20
description: |
  Supplier application review with attribute-based check applicability rules
---

# Supplier Application Review with Attribute-Based Checks

## Purpose
Evaluate supplier applications by applying attribute-based check applicability rules from a shared skill.

## When to Use
When reviewing supplier applications with attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID to evaluate applicability for
- [reuse skill: attribute-based-check-conditions | when: attribute combinations | provides: check applicability conditions]

## Workflow
1. **Determine Applicability**  
   [reuse skill: attribute-based-check-conditions | when: attribute combinations | provides: check applicability conditions]

2. **Inspect Checks**  
   - Perform inspections in any order. Each inspection consumes one tool call.  
   - For checks with no attribute dependency (e.g., Check A), inspect them regardless of other attributes.  

3. **Submit Report**  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any finding is defective.  
   - Finalize with `submit_report` on the 12th call, ensuring no duplicates or missing checks.  

## Verification
- Confirm all checks are evaluated against their defined attribute conditions from the shared skill.
- Validate findings against attribute-dependent rules from the shared skill.

## Constraints / Guardrails
- Each check depends on **at most two attributes**.  
- **Always inspect** checks with unconditional applicability (e.g., Check A).  
- **Complete all checks** even if defects are found.

## Output
- Report with applicable checks, findings, evidence IDs, and decision (`approve` or `request_changes`).
