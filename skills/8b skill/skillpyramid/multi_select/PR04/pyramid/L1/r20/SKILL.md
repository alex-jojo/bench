---
name: multi-select-pr04-r20
description: |
  Supplier Application Review Rules with Attribute-Based Applicability
---

# Supplier Application Review Rules with Attribute-Based Applicability

## Purpose
Evaluate supplier applications by inspecting checks based on attribute-driven applicability rules.

## When to Use
- When reviewing supplier applications for compliance
- When determining which checks to inspect based on attribute values

## Inputs / Expected Context
- Application attributes: settlement_channel, data_access, supplier_tier, onsite_service, settlement_region

## Workflow
[reuse skill: check-applicability-attribute-rules | when: evaluating check applicability | provides: attribute-based check rules]

1. **Determine Applicable Checks**:  
   - Use the shared attribute rules to identify applicable checks.  
   - For example:  
     - If `settlement_channel == "direct"` and `data_access == "personal"`, inspect **Check C**.  
     - If `supplier_tier == "premium"`, inspect **Check B** and **Check E**.  

2. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any defective findings (e.g., Check E) are detected.  

3. **Handle Unresolved Cases**:  
   - If a check’s applicability is unclear, inspect it and observe the reward to refine rules.  

## Verification
- Confirm attribute values match defined conditions  
- Validate that only applicable checks are inspected  
- Ensure findings align with attribute-based rules  

## Constraints / Guardrails
- Each check depends on at most two attributes  
- No attribute dependencies for Check A  
- Rules are derived from observed rewards (1 = applies, 0 = does not apply)  

## Output
- List of applicable checks with evidence IDs  
- Findings for each applicable check
