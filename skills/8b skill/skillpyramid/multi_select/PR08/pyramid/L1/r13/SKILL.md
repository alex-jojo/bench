---
name: multi-select-pr08-r13
description: |
  Supplier Application Review Policy with Mandatory Check Reuse
---

# Supplier Application Review Policy

## Purpose
Provides a reusable capability to apply review policy for supplier applications, delegating mandatory checks to a lower-level atomic skill.

## When to Use
- When reviewing supplier applications with mandatory checks for entity identity (A) and account ownership (B)
- When applying conditional checks for settlement channel, data access, and onsite service

## Inputs / Expected Context
- Application ID
- Applicant's name, credential, entity ID, and account owner's entity ID
- Settlement channel, region, data access type, and onsite service status

## Workflow
1. **Delegate Mandatory Checks**  
   [reuse skill: always-required-checks-a-b | when: entity identity or account ownership | provides: mandatory verification]  
   - Inspect Check A (Entity Identity) and Check B (Account Ownership) using the reusable skill.  

2. **Apply Conditional Checks**  
   - For `settlement_channel` = "direct": inspect Check C (Direct Settlement Documents).  
   - For `settlement_channel` = "platform": inspect Check D (Platform Payment Authorization).  
   - For `data_access` ≠ "none": inspect Check E (Data Processing Terms).  
   - For `onsite_service` = "true": inspect Check F (Onsite Staff Credentials).  

3. **Submit Report**  
   - Include findings for all applicable checks with their evidence IDs.  
   - Use `approve` if all applicable checks are consistent; otherwise, use `request_changes`.  

## Verification
- Confirm mandatory checks (A and B) are always inspected and have valid findings.  
- Ensure conditional checks are applied based on attribute values.  

## Constraints / Guardrails
- **Mandatory Checks**: A and B are always required, regardless of other attributes.  
- **Conditional Checks**: Dependent on at most two attributes (e.g., `settlement_channel` for C and D).  
- **Material Quality**: Defective findings require `request_changes` but do not invalidate check applicability.  

## Output
- Findings for all applicable checks with evidence IDs from successful inspections.  
- Decision: `approve` or `request_changes` based on findings.
