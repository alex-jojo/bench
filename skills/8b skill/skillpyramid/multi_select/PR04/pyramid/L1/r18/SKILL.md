---
name: multi-select-pr04-r18
description: |
  Supplier Application Review Rules with Attribute-Based Applicability Checks
---

# Supplier Application Review Rules with Attribute-Based Applicability Checks

## Purpose
Define applicability rules for supplier application checks by delegating logic to a shared atomic skill.

## When to Use
- When determining which checks to inspect for a supplier application
- When evaluating applicability based on settlement_channel, data_access, supplier_tier, and onsite_service

## Inputs / Expected Context
- Application attributes: settlement_channel, data_access, supplier_tier, onsite_service, settlement_region

## Workflow
1. **Delegate Applicability Checks**:  
   - Use [check-applicability-attribute-rules] to determine applicable checks based on attribute values.  
   - Always inspect Check A unless contradicted by future data.  
2. **Execute Applicable Checks**:  
   - For each applicable check, perform the inspection workflow using the inspect tool.  
   - Collect findings and evidence IDs from successful inspections.  
3. **Submit Report**:  
   - Include findings from applicable checks with evidence IDs.  
   - Use `approve` if all findings are consistent; otherwise, request changes.  

## Verification
- Confirm attribute values match defined conditions in [check-applicability-attribute-rules]  
- Validate that only applicable checks are inspected  
- Ensure findings align with attribute-based rules  

## Constraints / Guardrails
- Each check depends on at most two attributes  
- No attribute dependencies for Check A  
- Rules are derived from observed rewards (1 = applies, 0 = does not apply)  

## Output
- List of applicable checks with evidence IDs  
- Findings for each applicable check  

[reuse skill: check-applicability-attribute-rules | when: determining check applicability | provides: attribute-based rules]
