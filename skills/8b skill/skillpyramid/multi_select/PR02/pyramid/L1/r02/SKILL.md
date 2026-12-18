---
name: multi-select-pr02-r02
description: |
  Supplier Review Applicability Rules with Reuse
---

# Supplier Review Applicability Rules

## Purpose
Determine applicable checks for supplier applications using reusable attribute-dependent rules.

## When to Use
When evaluating a supplier application with attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Reusable check applicability rules from attribute-based-check-conditions

## Workflow
1. **Check A (Entity Identity)**  
   [reuse skill: attribute-based-check-conditions | when: always | provides: entity identity verification]  
   - Always inspect as per shared rule.

2. **Check B (Account Ownership)**  
   [reuse skill: attribute-based-check-conditions | when: supplier_tier == "premium" | provides: account ownership validation]  
   - Inspect if supplier tier is premium.

3. **Check F (Onsite Staff Credentials)**  
   [reuse skill: attribute-based-check-conditions | when: onsite_service == "true" and supplier_tier == "premium" | provides: onsite staff verification]  
   - Inspect only if onsite service is true and tier is premium.

4. **Other Checks (C, D, E)**  
   [reuse skill: attribute-based-check-conditions | when: attribute combinations | provides: conditional check applicability]  
   - Inspect based on settlement_channel, data_access, and other attributes.

## Verification
- Confirm all applicable checks are inspected and reported via reused rules.
- Validate findings against attribute-dependent conditions from attribute-based-check-conditions.

## Constraints / Guardrails
- Always inspect checks with unconditional applicability (e.g., Check A).
- Complete all checks even if defects are found.
- Reuse rules from attribute-based-check-conditions for consistency.

## Output
- Report with applicable checks, findings, evidence IDs, and decision (`approve` or `request_changes`).
