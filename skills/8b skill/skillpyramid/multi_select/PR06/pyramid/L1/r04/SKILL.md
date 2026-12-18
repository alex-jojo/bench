---
name: multi-select-pr06-r04
description: |
  Supplier Application Check Applicability Rules with Always Applicable Checks
---

# Supplier Application Check Applicability Rules (with Always Applicable Checks)

## Purpose
Determines which checks are required for supplier applications based on predefined rules, including always-required entity and ownership verification.

## When to Use
When evaluating supplier applications, this skill identifies applicable checks based on attributes like settlement_channel, data_access, and onsite_service. Always-applicable checks (A and B) are automatically included.

## Inputs / Expected Context
- Application attributes: settlement_channel, data_access, onsite_service
- Applicant's entity name and credential
- Account owner's entity ID
- Applicant's entity ID

## Workflow
1. [reuse skill: check-a-entity-identity | when: always | provides: entity verification]  
   - Verifies entity identity (Check A) for all applications.  
2. [reuse skill: check-b-account-ownership | when: always | provides: ownership verification]  
   - Verifies account ownership (Check B) for all applications.  
3. Evaluate conditional checks:  
   - **Check C**: If `settlement_channel` is `direct`, inspect direct settlement documents.  
   - **Check D**: If `settlement_channel` is `platform`, inspect platform payment authorization.  
   - **Check E**: If `data_access` is `personal`, verify data processing terms.  
   - **Check F**: If `onsite_service` is `false`, validate onsite staff credentials.  

## Verification
- Confirm always-applicable checks (A and B) are executed.  
- Validate conditional checks against their attribute dependencies.  
- Ensure no duplicate or missing checks in the report.  

## Constraints / Guardrails
- Always-applicable checks (A and B) must be executed regardless of other attributes.  
- Conditional checks (C, D, E, F) depend on specific attribute values and are mutually exclusive.  
- No exceptions allowed for always-applicable checks.  

## Output
- Findings from all applicable checks (A, B, and conditionally C/D/E/F).  
- Evidence IDs for each inspected check.  
- Decision: `approve` if all findings are consistent, `request_changes` if defects are found.
