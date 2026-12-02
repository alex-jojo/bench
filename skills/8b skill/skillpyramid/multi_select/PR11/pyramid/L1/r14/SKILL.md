---
name: multi-select-pr11-r14
description: |
  Supplier Application Review Rules with Applicability Check Reuse
---

# Supplier Application Review Rules with Applicability Check Reuse

## Purpose
Apply review rules for supplier applications by reusing a shared applicability logic skill to determine which checks (A-F) are applicable based on attribute combinations.

## When to Use
- When reviewing supplier applications with attributes like settlement_channel, data_access, or onsite_service
- When determining which checks require inspection based on attribute combinations

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check IDs (A-F) to evaluate applicability for

## Workflow
1. **Determine Applicability**:  
   - Use [reuse skill: check-applicability-attribute-combinations | when: attribute-based applicability checks | provides: applicability determination] for all checks (A-F).  

2. **Inspect Applicable Checks**:  
   - For each check, call `inspect(application_id, check_id)` to gather findings and evidence IDs.  
   - Prioritize checks with confirmed rules (e.g., A, B, E) to maximize reward efficiency.  

3. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs from inspections.  
   - Use `submit_report` only after completing all required checks, even if defects are found.  

## Verification
- Confirm that applicability is determined solely by the shared skill's logic.  
- Validate that all checks delegate to the shared skill without inline applicability rules.  

## Constraints / Guardrails
- No inline applicability logic; all checks must use the shared skill.  
- Rules are fixed across applications and based on documented attribute combinations.  

## Output
- Applicable check IDs with findings and evidence IDs from inspections.  
- A final decision (approve/request_changes) based on inspection results.
