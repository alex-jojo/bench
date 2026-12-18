---
name: multi-select-pr04-r04
description: |
  Determine check applicability using shared attribute-based rules
---

# Supplier Application Check Applicability Rules

## Purpose
Determine which checks are applicable based on shared attribute-based rules, delegating to a reusable skill for consistency.

## When to Use
- When evaluating check applicability for a supplier application
- When determining which checks to inspect based on attribute values

## Inputs / Expected Context
- Application attributes: settlement_channel, data_access, supplier_tier, onsite_service, settlement_region

## Workflow
[reuse skill: check-applicability-attribute-rules | when: attribute-based applicability | provides: standardized check selection]

1. **Inspect Applicable Checks**:  
   - Use findings from `check-applicability-attribute-rules` to determine which checks apply.  
   - Example: If `onsite_service == true`, Check B is applicable; if `data_access == "anonymous"`, Check E is applicable.  

2. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., `account_owner_mismatch` in Check B).  

## Verification
- Confirm attribute values match defined conditions in the shared skill  
- Validate that only applicable checks are inspected  
- Ensure findings align with attribute-based rules from the shared skill  

## Constraints / Guardrails
- Delegates to `check-applicability-attribute-rules` for standardized applicability logic  
- No attribute dependencies for Check A (always applicable)  
- Rules are derived from observed rewards (1 = applies, 0 = does not apply)  

## Output
- List of applicable checks with evidence IDs  
- Findings for each applicable check
