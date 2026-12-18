---
name: multi-select-pr04-r17
description: |
  Supplier Application Review Rules with Attribute-Based Applicability Checks
---

# Supplier Application Review Rules  

## Purpose  
Determine applicable checks for supplier applications using attribute-based rules from a shared skill.  

## When to Use  
- When evaluating check applicability for a supplier application  
- When determining which checks to inspect based on attribute values  

## Inputs / Expected Context  
- Application attributes: settlement_channel, data_access, supplier_tier, onsite_service, settlement_region  

## Workflow  
1. **Determine Applicable Checks**:  
   [reuse skill: check-applicability-attribute-rules | when: attribute values are known | provides: attribute-based applicability rules]  
   - Use the shared skill to identify applicable checks based on public attributes.  

2. **Inspect Applicable Checks**:  
   - Perform inspections for all checks identified in step 1.  
   - Collect findings and evidence IDs from successful inspections.  

3. **Submit Report**:  
   - Include findings and evidence IDs from all applicable checks.  
   - Use `request_changes` if any check has a defective finding.  

## Verification  
- Confirm attribute values match defined conditions in the shared skill.  
- Validate that only applicable checks are inspected.  
- Ensure findings align with attribute-based rules from the shared skill.  

## Constraints / Guardrails  
- Relies on the shared skill for attribute-based applicability logic.  
- No attribute dependencies for Check A (always applicable).  
- Rules are derived from observed rewards (1 = applies, 0 = does not apply).  

## Output  
- List of applicable checks with evidence IDs  
- Findings for each applicable check
