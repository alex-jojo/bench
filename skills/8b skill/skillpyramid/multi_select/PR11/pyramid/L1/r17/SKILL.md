---
name: multi-select-pr11-r17
description: |
  Supplier Application Review Rules with Reuse of Applicability Checker
---

# Supplier Application Review Rules with Reuse

## Purpose
Evaluate check applicability for supplier applications using attribute-based rules and delegate to a shared applicability checker.

## When to Use
- When determining which checks (A-F) are required for a supplier application
- When attributes like settlement_channel, data_access, or onsite_service are present

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID (A-F) to evaluate

## Workflow
1. **Extract Attributes**: Retrieve `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application profile.  
2. **Determine Applicable Checks**:  
   [reuse skill: check-applicability-attribute-combinations | when: attributes are available | provides: applicability decision]  
3. **Inspect Checks**: Perform `inspect` calls for applicable checks in any order, prioritizing checks with confirmed rules (e.g., Check F for `onsite_service = true`).  
4. **Submit Report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.  
   - Ensure no duplicate or missing checks in the report.  

## Verification
- Confirm reward 1 for applicable checks and reward 0 for inapplicable ones  
- Validate against observed attribute combinations in historical trajectories  

## Constraints / Guardrails
- Each check depends on at most two attributes  
- Rules are fixed across applications  
- No attribute dependencies beyond those explicitly documented  

## Output
- Applicable check IDs with reward status (1 or 0)  
- Evidence IDs from successful inspections
