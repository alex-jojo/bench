---
name: multi-select-pr04-r02
description: |
  Supplier Application Check Applicability Rules with Reuse
---

# Supplier Application Check Applicability Rules with Reuse

## Purpose
Determine which checks are applicable based on public attributes using a shared reusable skill.

## When to Use
- When evaluating check applicability for a supplier application
- When determining which checks to inspect based on attribute values

## Inputs / Expected Context
- Application attributes: settlement_channel, data_access, supplier_tier, onsite_service, settlement_region

## Workflow
[reuse skill: check-applicability-attribute-rules | when: attribute-based applicability | provides: check applicability rules]

1. **Inspect Applicable Checks**:  
   - Use the shared skill to determine which checks apply based on attribute values.  
   - Inspect all checks identified by the shared skill's rules.  

2. **Submit Report**:  
   - Include only applicable checks with observed findings and evidence IDs.  
   - Use `request_changes` if any finding is defective.  
   - Reserve one call for submission.  

## Verification
- Confirm attribute values match defined conditions in the shared skill  
- Validate that only applicable checks are inspected  
- Ensure findings align with attribute-based rules from the shared skill  

## Constraints / Guardrails
- Delegates applicability determination to the shared skill  
- No attribute dependencies for Check A (always required)  
- Rules are derived from observed rewards (1 = applies, 0 = does not apply)  

## Output
- List of applicable checks with evidence IDs  
- Findings for each applicable check
