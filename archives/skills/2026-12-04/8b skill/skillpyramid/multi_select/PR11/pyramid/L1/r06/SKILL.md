---
name: multi-select-pr11-r06
description: |
  Supplier Application Review Rules with Applicability Check Reuse
---

# Supplier Application Review Rules with Applicability Check Reuse

## Purpose
Determine applicable checks for supplier applications by reusing a shared attribute-based applicability evaluation skill.

## When to Use
- When reviewing supplier applications with attribute-based check requirements
- When attribute combinations (settlement_channel, data_access, etc.) influence check applicability

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID (A-F) to evaluate
- Reuse reference to check-applicability-attribute-combinations

## Workflow
1. **Reuse Applicability Logic**:  
   [reuse skill: check-applicability-attribute-combinations | when: attribute-based check evaluation | provides: standardized applicability determination]  
   Use the shared skill to evaluate which checks (A-F) apply based on attribute combinations.

2. **Inspect Applicable Checks**:  
   For each applicable check identified:  
   - Call `inspect(application_id, check_id)`  
   - Record findings and evidence IDs from successful inspections  

3. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs  
   - Use `request_changes` if any defective findings exist  
   - Final decision: `approve` or `request_changes`

## Verification
- Confirm applicability rules match documented attribute dependencies  
- Validate that all checks (A-F) are evaluated through the shared skill  
- Ensure defective findings trigger appropriate decisions

## Constraints / Guardrails
- Reuse the shared skill for all applicability evaluations  
- Do not reimplement attribute-based rules in this skill  
- Maintain alignment with fixed review policy across applications

## Output
- Applicable check IDs with reward status (1 or 0)  
- Evidence IDs from successful inspections  
- Final decision: `approve` or `request_changes`
