---
name: multi-select-pr04-r05
description: |
  Supplier Application Review Rules with Check A Reuse
---

# Supplier Application Review Rules

## Purpose
Apply review rules for supplier applications, starting with mandatory entity identity verification (Check A) and proceeding to conditional checks based on application attributes.

## When to Use
When reviewing supplier applications that require entity identity verification as a mandatory prerequisite, followed by conditional checks for account ownership, settlement documents, payment authorization, data processing terms, and onsite staff credentials.

## Inputs / Expected Context
- Application attributes: `settlement_channel`, `onsite_service`, `data_access`, `supplier_tier`
- Applicant's name from application
- Credential name from verification records

## Workflow
1. [reuse skill: check-entity-identity | when: always required | provides: entity identity verification]
2. If `settlement_channel == "platform"`, inspect Check D (Platform payment authorization)
3. If `onsite_service == true`, inspect Check F (Onsite staff credentials)
4. If `data_access != "none"`, inspect Check E (Data processing terms)
5. Always inspect Check B (Account ownership)
6. For Check C (Direct settlement documents), inspect only if `settlement_channel == "direct"`

## Verification
Confirm entity identity match (Check A) and validate conditional checks based on attribute values. Use evidence IDs from successful inspections to build the final report.

## Constraints / Guardrails
- Check A is always required regardless of other attributes
- Conditional checks (B-F) depend on specific attribute values
- Must inspect all applicable checks before submitting the report
- Defective findings in any check require request_changes

## Output
Evidence IDs from inspections of all applicable checks (A-F), with findings indicating compliance or defects
