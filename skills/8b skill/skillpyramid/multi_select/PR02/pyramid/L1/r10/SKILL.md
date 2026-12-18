---
name: check-applicability-rules
description: |
  Determine applicable checks by reusing attribute-based conditions for supplier applications
---

# Check Applicability Rules

## Purpose
Identify applicable checks using pre-defined attribute conditions from a shared atomic skill.

## When to Use
When evaluating a supplier application with attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID to evaluate applicability for

## Workflow
[reuse skill: attribute-based-check-conditions | when: attribute combinations | provides: check applicability conditions]

1. **Evaluate Applicability Conditions**  
   - Use shared conditions from `attribute-based-check-conditions` to determine check applicability  
   - For each check ID, verify against its defined attribute requirements  

2. **Inspect Required Checks**  
   - Inspect all checks with conditional applicability based on attribute matches  
   - Always inspect checks marked as unconditional (e.g., Check A)  

3. **Compile Findings**  
   - Aggregate evidence IDs and findings from inspections  
   - Ensure all applicable checks are included in the final report  

## Verification
- Confirm all checks are evaluated against shared attribute conditions.  
- Validate that each check depends on at most two attributes.  
- Ensure findings match the conditions from `attribute-based-check-conditions`.

## Constraints / Guardrails
- **MUST reuse** `attribute-based-check-conditions` as the atomic condition evaluator.  
- **Cannot redefine** any applicability rules - only delegate to the shared skill.  
- **Must inspect** all checks with unconditional applicability (e.g., Check A).  
- **Complete all checks** even if defects are found in material evidence.

## Output
- Report with applicable checks, findings, evidence IDs, and decision (`approve` or `request_changes`)
