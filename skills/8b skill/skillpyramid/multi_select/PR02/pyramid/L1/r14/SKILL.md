---
name: multi-select-pr02-r14
description: |
  Supplier Application Check Applicability Rules with Reuse
---

# Supplier Application Check Applicability Rules

## Purpose
Determine which checks to apply based on attribute combinations by reusing lower-level applicability rules.

## When to Use
When evaluating a supplier application with attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check applicability rules defined by at most two attributes

## Workflow
[reuse skill: attribute-based-check-conditions | when: attribute combinations | provides: check applicability conditions]

1. **Determine Applicability**:  
   - Use the reusable rules from `attribute-based-check-conditions` to identify applicable checks.  
   - For example:  
     - If `settlement_channel: direct`, the reusable rules will trigger Check C.  
     - If `data_access: personal`, the reusable rules will trigger Check E.  

2. **Submit Report**:  
   - Include **only applicable checks** with their findings and evidence IDs.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.  

3. **Handle Unresolved Cases**:  
   - For checks with ambiguous rules, additional trajectories may be required to confirm dependencies.  

## Verification
- Confirm all applicable checks are inspected and reported.  
- Validate findings against attribute-dependent conditions defined in `attribute-based-check-conditions`.

## Constraints / Guardrails
- Each check depends on **at most two attributes**.  
- **Always inspect** checks with unconditional applicability (e.g., Check A).  
- **Complete all checks** even if defects are found.

## Output
- Report with applicable checks, findings, evidence IDs, and decision (`approve` or `request_changes`)
