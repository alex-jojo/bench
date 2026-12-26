---
name: dependency-w11-r19
description: |
  Ensure packaging prerequisite validation before delivery attempts
---

# Packaging Prerequisite Validation for Delivery

## Purpose  
Confirm delivery prerequisites are validated via shared logic before executing `deliver`, ensuring compliance with acceptance rules.

## When to Use  
Before executing `deliver` when delivery rules require `output:package_unit` as a prerequisite, as indicated by prior failure observations.

## Inputs / Expected Context  
- Current `available_outputs` (from `inspect`)  
- Delivery acceptance rules (implied requirement for `output:package_unit` based on prior failure)  

## Workflow  
1. [reuse skill: validate-processing-prerequisites | when: before delivery | provides: prerequisite validation]  
2. Proceed with `deliver` execution, trusting validation ensures all prerequisites are satisfied  

## Verification  
- Confirm `deliver` is executed only after successful validation of prerequisites  
- Ensure no redundant processing steps are initiated (validation prevents this)  

## Constraints / Guardrails  
- Do not bypass `validate-processing-prerequisites` before delivery  
- Rely exclusively on shared validation logic to prevent workpiece scrapping  

## Output  
A delivery attempt that complies with acceptance rules, confirmed via prerequisite validation workflow
