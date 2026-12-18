---
name: multi-select-pr02-r17
description: |
  Supplier Review Check Applicability Rules with Reuse of Attribute Conditions
---

## Purpose
Determine which checks to apply based on attribute combinations using shared conditions from attribute-based-check-conditions.

## When to Use
When evaluating a supplier application with attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Reuse of attribute-dependent check applicability conditions from [reuse skill: attribute-based-check-conditions | when: attribute combinations | provides: check applicability]

## Workflow
1. **Check Applicability**  
   [reuse skill: attribute-based-check-conditions | when: attribute combinations | provides: check applicability conditions]  

2. **Inspect Checks**  
   - Call `inspect(application_id, check_id)` for applicable checks.  
   - Collect findings and evidence IDs from valid inspections (reward 1).  

3. **Submit Report**  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `submit_report` with `decision: approve` if all findings are consistent; otherwise, use `request_changes`.  

## Verification
- Confirm all checks are evaluated against conditions from [reuse skill: attribute-based-check-conditions].
- Validate findings against attribute-dependent rules from [reuse skill: attribute-based-check-conditions].

## Constraints / Guardrails
- Each check depends on **at most two attributes**.  
- **Always inspect** checks with unconditional applicability (e.g., Check A).  
- **Complete all checks** even if defects are found.

## Output
- Report with applicable checks, findings, evidence IDs, and decision (`approve` or `request_changes`).
