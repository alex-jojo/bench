---
name: multi-select-pr02-r03
description: |
  Supplier Application Review Rules with Reused Applicability Checks
---

# Supplier Application Review Rules

## Purpose
Determine applicable checks for supplier applications using attribute-based rules from a shared skill.

## When to Use
When evaluating supplier applications with attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID to evaluate applicability for

## Workflow
[reuse skill: attribute-based-check-conditions | when: attribute combinations | provides: check applicability conditions]

1. **Check Applicability**  
   - Use `attribute-based-check-conditions` to evaluate which checks apply based on attributes.  
   - Example: Check F applies when `onsite_service: true` and `supplier_tier: premium`.  

2. **Execute Inspections**  
   - Call `inspect(application_id, check_id)` for all applicable checks.  
   - Collect findings and evidence IDs for each inspected check.  

3. **Submit Report**  
   - Include findings and evidence IDs for all applicable checks.  
   - Decision: `approve` if all checks pass, `request_changes` if defects are found.  

## Verification
- Confirm all checks are evaluated against conditions from `attribute-based-check-conditions`.  
- Validate findings against attribute-dependent rules from the shared skill.

## Constraints / Guardrails
- Each check depends on **at most two attributes**.  
- **Always inspect** checks with unconditional applicability (e.g., Check A).  
- **Complete all checks** even if defects are found.

## Output
- Report with applicable checks, findings, evidence IDs, and decision (`approve` or `request_changes`).
