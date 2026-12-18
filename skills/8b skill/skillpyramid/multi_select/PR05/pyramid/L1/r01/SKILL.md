---
name: multi-select-pr05-r01
description: |
  Supplier Application Check Applicability Rules with Attribute-based Determination
---

# Supplier Application Check Applicability Rules with Attribute-based Determination

## Purpose
Evaluate which checks are applicable for a supplier application based on five public attributes, then inspect and report findings.

## When to Use
- When assessing check requirements for a supplier application
- When determining which checks to inspect based on attribute combinations

## Inputs / Expected Context
- settlement_channel (platform/direct)
- data_access (none/anonymous/personal)
- supplier_tier (standard/premium)
- onsite_service (true/false)
- settlement_region (domestic/overseas)

## Workflow
1. **Determine Applicability**:  
   ```text
   [reuse skill: attribute-based-check-applicability | when: attribute evaluation | provides: check list]
   ```  
   Use the shared skill to evaluate which checks are applicable based on the five public attributes.  
2. **Inspect Checks**: For each applicable check, perform inspection as per the policy.  
3. **Submit Report**: Include all applicable checks with findings and evidence IDs. If any finding is defective, use `request_changes`; otherwise, use `approve`.  

## Verification
- Confirm checks are selected based on attribute values
- Ensure no checks are included that don't match defined conditions

## Constraints / Guardrails
- Only uses the five public attributes
- Does not include task-specific logic
- Follows the policy of at most two attribute dependencies per check

## Output
- List of applicable checks with evidence IDs
- Decision to approve or request changes based on findings
