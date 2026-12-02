---
name: multi-select-pr11-r12
description: |
  Supplier Application Review Rules with Applicability Check
---

# Supplier Application Review Rules with Applicability Check

## Purpose
Apply review rules to determine applicable checks for supplier applications using shared applicability logic.

## When to Use
- When evaluating check applicability based on attribute combinations
- When attributes like settlement_channel, data_access, or onsite_service are present

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID (A-F) to evaluate

## Workflow
1. **Determine Attributes**: Extract `supplier_tier`, `settlement_region`, `settlement_channel`, `data_access`, `onsite_service` from the application.
2. **Select Applicable Checks**:  
   - [reuse skill: check-applicability-attribute-combinations | when: supplier_tier == "premium" | provides: check applicability] for Check A  
   - [reuse skill: check-applicability-attribute-combinations | when: settlement_channel == "direct" | provides: check applicability] for Check B  
   - [reuse skill: check-applicability-attribute-combinations | when: settlement_channel == "platform" | provides: check applicability] for Check C  
   - [reuse skill: check-applicability-attribute-combinations | when: data_access == "personal" | provides: check applicability] for Check D  
   - [reuse skill: check-applicability-attribute-combinations | when: onsite_service == true | provides: check applicability] for Check E  
   - [reuse skill: check-applicability-attribute-combinations | when: settlement_channel == "direct" or supplier_tier == "premium" | provides: check applicability] for Check F  
3. **Inspect Checks**: Perform inspections in any order, prioritizing checks with confirmed applicability.  
4. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any finding is defective.  
   - Use `approve` if all findings are consistent.  

## Verification
- Confirm applicability based on shared attribute combination logic
- Validate against observed attribute combinations in historical trajectories

## Constraints / Guardrails
- Delegates to fixed shared logic for applicability determination
- No attribute dependencies beyond those explicitly documented in the shared skill

## Output
- Applicable check IDs with reward status (1 or 0)
- Evidence IDs from successful inspections
