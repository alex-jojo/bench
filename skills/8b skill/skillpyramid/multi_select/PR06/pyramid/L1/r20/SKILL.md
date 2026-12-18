---
name: multi-select-pr06-r20
description: |
  Supplier Application Check Applicability Rules with Shared Entity Verification
---

# Supplier Application Check Applicability Rules with Shared Entity Verification

## Purpose
Determines which checks apply to a supplier application based on predefined rules, reusing shared entity verification checks for all applications.

## When to Use
When evaluating supplier applications, this skill determines which checks (A-F) are applicable based on application attributes and policy rules.

## Inputs / Expected Context
- Application attributes: settlement_channel, onsite_service, data_access, settlement_region
- Applicant's name (applicant_name)
- Credential name (credential_name)
- Account owner's entity ID
- Applicant's entity ID

## Workflow
1. [reuse skill: check-a-entity-identity | when: always | provides: entity verification]
   - Perform Check A (Entity identity) for all applications
   - Verify applicant name matches credential name

2. Inspect conditional checks based on attributes:
   - If settlement_channel is direct → inspect Check C (Direct settlement documents)
   - If onsite_service is true → inspect Check F (Onsite staff credentials)
   - If settlement_channel is platform → inspect Check D (Platform payment authorization)
   - If data_access is personal → inspect Check E (Data processing terms)

3. Compile findings from all applicable checks
4. Submit report with findings and evidence IDs

## Verification
- Confirm Check A (entity verification) is performed first
- Validate conditional checks match attribute values
- Ensure all applicable checks are included in the report
- Verify findings align with inspection evidence

## Constraints / Guardrails
- Entity verification (Check A) must be performed regardless of other attributes
- Conditional checks (C-F) depend on specific attribute values
- No check may be skipped without proper attribute matching
- Reuse reference must be used for shared entity verification

## Output
- Report containing findings from all applicable checks (A-F)
- Evidence IDs linking findings to inspection results
- Decision: approve or request_changes based on findings consistency
