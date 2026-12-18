---
name: multi-select-pr02-r06
description: |
  Determines applicable checks using attribute-based conditions from attribute-based-check-conditions
---

# Multi-Select PR02 R06

## Purpose
Evaluate check applicability by referencing predefined attribute conditions for supplier applications.

## When to Use
When assessing supplier applications with attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID to evaluate applicability for

## Workflow
[reuse skill: attribute-based-check-conditions | when: attribute combinations match | provides: check applicability conditions]

1. **Check Applicability**:  
   - Reference attribute-based-check-conditions to determine applicable checks based on attribute combinations.  
   - Inspect all applicable checks as per the referenced skill's workflow.  

2. **Submit Report**:  
   - Include applicable checks with findings and evidence IDs.  
   - Use `request_changes` if any finding is defective.  
   - Complete all applicable checks regardless of defects.  

## Verification
- Confirm all checks are evaluated against their defined attribute conditions from attribute-based-check-conditions.  
- Validate findings against the specific attribute combinations in attribute-based-check-conditions.

## Constraints / Guardrails
- Must reference attribute-based-check-conditions for all attribute-based applicability decisions.  
- Always inspect checks with unconditional applicability (e.g., Check A).  
- Complete all checks even if defects are found.

## Output
- Report with applicable checks, findings, evidence IDs, and decision (`approve` or `request_changes`).
