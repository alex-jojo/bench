---
name: multi-select-pr08-r17
description: |
  Supplier Application Check Applicability Rules with Reused Checks
---

# Provisional Skill: Supplier Application Check Applicability Rules  

## Purpose
Provides rules for determining applicable checks in supplier applications, delegating mandatory checks (A and B) to a reusable atomic skill.

## When to Use
- When evaluating check applicability based on settlement_channel and other attributes
- When verifying entity identity (Check A) and account ownership (Check B) through a reusable skill

## Inputs / Expected Context
- Application ID
- Settlement_channel, settlement_region, data_access, onsite_service, supplier_tier
- Applicant's name, credential, entity ID, account owner's entity ID

## Workflow
1. **Delegate Mandatory Checks (A and B)**  
   [reuse skill: always-required-checks-a-b | when: check A and B | provides: entity identity and account ownership]  
   - Inspect Check A (Entity Identity) and Check B (Account Ownership) using the shared atomic skill.  
   - Record findings and evidence IDs from successful inspections.  

2. **Check D (Platform Payment Authorization)**  
   - If `settlement_channel` is **platform**, inspect Check D.  
   - Verify authorizing entity and signature record using `inspect(application_id, "D")`.  

3. **Submit Report**  
   - Include findings for all applicable checks (A, B, and D if applicable) with evidence IDs.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.  

## Verification
- Confirm mandatory checks (A and B) are delegated to the shared skill.  
- Ensure Check D is applied only when `settlement_channel` is **platform**.  
- Validate that findings from all inspected checks are included in the report.  

## Constraints / Guardrails
- **Mandatory Checks**: A and B are always required, regardless of other attributes.  
- **No Attribute Dependencies**: Applicability of A and B is not tied to settlement_region, settlement_channel, or other attributes.  
- **Defective Material**: Defective findings (e.g., name mismatches) require `request_changes` but do not invalidate the check's requirement.  

## Output
- Findings for Check A, Check B, and Check D (if applicable) with evidence IDs.  
- Decision: `approve` or `request_changes` based on findings.
