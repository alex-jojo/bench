---
name: multi-select-pr10-r03
description: |
  Supplier Application Review Rules with Check C Reuse
---

# Supplier Application Review Rules with Check C Reuse

## Purpose
Applies review rules to supplier applications, reusing direct settlement document verification for direct payment channels.

## When to Use
- When reviewing supplier applications with settlement_channel, onsite_service, data_access, and supplier_tier attributes

## Inputs / Expected Context
- `settlement_channel` (direct/platform)
- `onsite_service` (true/false)
- `data_access` (none/anonymous/personal)
- `supplier_tier` (standard/premium)
- Application ID for inspections

## Workflow
1. **Check Entity Identity (A)**  
   [reuse skill: check-entity-identity | when: always | provides: Entity name verification]  
   - Verify applicant's name matches credential records

2. **Check Account Ownership (B)**  
   [reuse skill: check-account-ownership | when: always | provides: Entity ID validation]  
   - Confirm account owner's entity ID matches applicant

3. **Check Data Processing Terms (E)**  
   [reuse skill: check-data-processing-terms | when: data_access == "personal" | provides: Data policy validation]  
   - Verify purpose limitations, access controls, and deletion terms exist

4. **Check Onsite Staff Credentials (F)**  
   [reuse skill: check-onsite-staff-credentials | when: onsite_service == "true" | provides: Staff verification]  
   - Validate staff member's employer and credential validity

5. **Check Direct Settlement Documents (C)**  
   [reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: Document validation]  
   - Inspect document number, issuer verification, and validity on application date

## Verification
- Confirm all applicable checks are inspected with valid findings
- Validate reuse references trigger correctly based on attributes
- Ensure defective findings prompt "request_changes" decision

## Constraints / Guardrails
- Only apply Check C when settlement_channel is "direct"
- Maintain separate checks for platform settlements (Check D)
- Preserve attribute dependencies for all checks
- Do not modify core validation logic in reused skills

## Output
- Report with applicable checks, findings, and evidence IDs
- "approve" or "request_changes" decision based on defectiveness
- Complete all applicable checks regardless of findings
