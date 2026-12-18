---
name: supplier-application-review-policy
description: |
  High-level framework for evaluating supplier applications through conditional check rules based on attribute combinations
---

# Supplier Application Review Policy

## Purpose
Determine which checks to apply to supplier applications based on attribute combinations, inspect applicable checks, and decide approval status.

## When to Use
When reviewing a supplier application with attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check applicability rules defined by at most two attributes
- Inspection evidence from tool calls

## Workflow
1. **Determine Applicability**  
   [reuse skill: attribute-based-check-conditions | when: attribute combinations | provides: check applicability conditions]  
   - Use attribute-dependent rules from the attribute-based-check-conditions skill to identify applicable checks.  

2. **Inspect Checks**  
   - Call `inspect(application_id, check_id)` for all applicable checks.  
   - Collect findings and evidence IDs from valid inspections (reward 1).  

3. **Submit Report**  
   - Include all applicable checks with findings and evidence IDs.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.  
   - Complete all applicable checks even after defects are found.  

## Verification
- Confirm all applicable checks are inspected and reported.  
- Validate findings against attribute-dependent rules from the attribute-based-check-conditions skill.  

## Constraints / Guardrails
- Each check depends on **at most two attributes** (e.g., `supplier_tier` and `onsite_service` for Check F).  
- **Always inspect** checks with unconditional applicability (e.g., Check A).  
- **Complete all checks** even if defects are found; do not skip based on intermediate results.  

## Output
- Report with applicable checks, findings, evidence IDs, and decision (`approve` or `request_changes`).
