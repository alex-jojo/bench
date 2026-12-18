---
name: multi-select-pr02-r13
description: |
  Supplier Application Check Applicability Rules (reused from attribute-based-check-conditions)
---

# Supplier Application Check Applicability Rules

## Purpose
Determine applicable checks using attribute-dependent rules from a lower-level skill.

## When to Use
When evaluating a supplier application with attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID to evaluate applicability for

## Workflow
[reuse skill: attribute-based-check-conditions | when: attribute combinations | provides: check applicability conditions]

1. **Evaluate Applicability Conditions**:  
   - Use `attribute-based-check-conditions` to determine which checks apply based on attribute combinations.  
   - Example: If `onsite_service == "true"` and `supplier_tier == "premium"`, Check F is required.  

2. **Submit Report**:  
   - Include only applicable checks with findings and evidence IDs from inspections.  
   - Use `approve` if all applicable checks are consistent; otherwise, use `request_changes`.  

3. **Reserve One Call for Submission**:  
   - Ensure the final call is `submit_report` to complete the episode.  

## Verification
- Confirm all checks are evaluated against their defined attribute conditions.  
- Validate that each check depends on at most two attributes.  

## Constraints / Guardrails
- **MUST reuse** `attribute-based-check-conditions` for all applicability decisions.  
- **Do not reimplement** check conditions; delegate to the lower-level skill.  
- **Complete all checks** even if defects are found.  

## Output
- Report with applicable checks, findings, evidence IDs, and decision (`approve` or `request_changes`).
