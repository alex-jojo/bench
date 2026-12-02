---
name: multi-select-pr11-r19
description: |
  Supplier Application Review Rules with Reused Applicability Logic
---

# Supplier Application Review Rules

## Purpose
Evaluate applicability of checks (A-F) using attribute-based logic and inspect applicable checks for supplier applications.

## When to Use
- When determining check applicability for supplier applications
- When attributes like settlement_channel, data_access, or onsite_service are present

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID (A-F) to evaluate

## Workflow
1. **Check Applicability**:  
   [reuse skill: check-applicability-attribute-combinations | when: attribute-based applicability checks | provides: reward status (1/0) for checks A-F]  
   Use this skill to evaluate which checks apply based on attribute combinations.  

2. **Inspect Applicable Checks**:  
   Use `inspect(application_id, check_id)` for checks returned by the reused skill.  
   Collect findings and evidence IDs from successful inspections.  

3. **Submit Report**:  
   Include all applicable checks with their findings and evidence IDs.  
   Use `submit_report` with `decision: request_changes` if any finding is defective.  

4. **Handle Unresolved Cases**:  
   If an attribute combination is unobserved, preserve alternative explanations.  

## Verification
- Confirm reward 1 for applicable checks and reward 0 for inapplicable ones  
- Validate against observed attribute combinations in historical trajectories  

## Constraints / Guardrails
- Applicability rules are determined by the shared skill  
- No attribute dependencies beyond those documented in the shared skill  
- Rules are fixed across applications  

## Output
- Applicable check IDs with reward status (1 or 0)  
- Evidence IDs from successful inspections
