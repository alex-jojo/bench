---
name: multi-select-pr08-r07
description: |
  Supplier Application Check Applicability Rules with Reused Mandatory Checks
---

# Supplier Application Check Applicability Rules

## Purpose
Provides rules for determining applicable checks in supplier applications, reusing mandatory checks for entity identity (A) and account ownership (B) from a lower-level skill.

## When to Use
- When evaluating check applicability for supplier applications
- When verifying entity identity (Check A) and account ownership (Check B) through a reusable skill
- Always required for all applications regardless of attributes

## Inputs / Expected Context
- Application ID
- Applicant's name and credential name
- Applicant's entity ID and account owner's entity ID
- Settlement channel, data access, and onsite service attributes

## Workflow
1. [reuse skill: always-required-checks-a-b | when: verifying mandatory checks | provides: entity identity and account ownership validation]
2. **Check D (Platform Payment Authorization)**  
   - Use `inspect(application_id, "D")` when `settlement_channel` is **platform**.  
   - Verify `authorized_entity_id` matches `applicant_entity_id` and `signature_verified` is true.  

3. **Check E (Data Processing Terms)**  
   - Use `inspect(application_id, "E")` when `data_access` is **personal**.  
   - Confirm all terms (`purpose_limitation`, `access_control`, `deletion`) are present.  

4. **Conditional Checks**  
   - Inspect **C (Direct Settlement Documents)** if `settlement_channel` is **direct**.  
   - Inspect **F (Onsite Staff Credentials)** if `onsite_service` is **true**.  

5. **Submit Report**  
   - Include findings for all applicable checks with evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., mismatched IDs or missing terms).  

## Verification
- Confirm mandatory checks (A and B) are delegated to the reusable skill.  
- Ensure conditional checks (C, D, E, F) are applied based on attribute values.  
- Validate report includes all applicable checks with correct findings.  

## Constraints / Guardrails
- **Mandatory Checks**: A and B must always be inspected through the reusable skill.  
- **No Attribute Overrides**: Applicability of A and B is not dependent on other attributes.  
- **Conditional Checks**: C, D, E, F depend on specific attribute values (direct/platform, personal, onsite_service).
