---
name: supplier-checks-applicability
description: |
  Determines applicable checks for supplier applications using mandatory entity identity and account ownership verification
---

# Supplier Application Check Applicability Rules

## Purpose
Identifies which checks (A-F) are required for supplier applications by reusing mandatory entity identity (A) and account ownership (B) verification.

## When to Use
- When evaluating check applicability for supplier applications
- After verifying mandatory checks (A and B) via [reuse skill: always-required-checks-a-b | when: mandatory checks | provides: entity identity and account ownership verification]

## Inputs / Expected Context
- Application ID
- Applicant's name and credential name
- Applicant's entity ID and account owner's entity ID
- Settlement region (domestic/overseas)
- Settlement channel (direct/platform)
- Data access level (none/anonymous/personal)
- Onsite service status (true/false)
- Supplier tier (standard/premium)

## Workflow
1. [reuse skill: always-required-checks-a-b | when: mandatory checks | provides: entity identity and account ownership verification]
2. Inspect **Check C (Direct Settlement Documents)** if `settlement_channel` is `direct`.  
3. Inspect **Check D (Platform Payment Authorization)** if `settlement_channel` is `platform` or `data_access` is `personal`.  
4. Inspect **Check E (Data Processing Terms)** if `data_access` is `personal` or `onsite_service` is `true`.  
5. Inspect **Check F (Onsite Staff Credentials)** if `onsite_service` is `true` or `supplier_tier` is `premium`.  
6. Submit a report with all applicable checks, using findings and evidence IDs from successful inspections.  
7. Use `approve` if all required checks pass; otherwise, use `request_changes`.

## Verification
- Confirm mandatory checks (A and B) are inspected via reuse reference.  
- Validate conditional checks (C-F) are applied based on attribute values.  
- Ensure no attribute dependencies override mandatory check requirements.

## Constraints / Guardrails
- **Mandatory Checks**: A and B must always be inspected regardless of attributes.  
- **Conditional Checks**: C-F depend on specific attribute combinations.  
- **No Attribute Overrides**: Mandatory checks cannot be skipped even if attributes suggest otherwise.  
- **Material Quality**: Defective findings in conditional checks require `request_changes` but do not invalidate mandatory checks.

## Output
- Findings for all applicable checks with evidence IDs from successful inspections.  
- Decision: `approve` or `request_changes` based on findings.
