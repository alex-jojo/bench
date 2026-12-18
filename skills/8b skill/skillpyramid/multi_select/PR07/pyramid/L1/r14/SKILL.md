---
name: multi-select-pr07-r14
description: |
  Supplier Application Review Rules with Reused Mandatory Checks
---

# Supplier Application Review Rules

## Purpose
Apply conditional checks for supplier applications, reusing mandatory checks A and B through a shared skill.

## When to Use
- For supplier applications requiring conditional validation
- After verifying entity identity and account ownership
- When evaluating settlement, data access, or onsite service attributes

## Inputs / Expected Context
- Application ID
- Settlement_channel, settlement_region, data_access, onsite_service, supplier_tier
- Applicant name, credential name, entity ID, account owner ID

## Workflow
[reuse skill: always-required-checks | when: any application | provides: entity verification]

1. **Mandatory Checks (A and B)**  
   - Delegated to `always-required-checks` for entity identity and account ownership verification  
   - Always executed regardless of attributes  

2. **Conditional Checks**  
   - **Check D (Platform Payment Authorization)**  
     - Apply if `settlement_channel` is "platform"  
     - Use `inspect(application_id, "D")` to verify authorizing entity and signature  

   - **Check F (Onsite Staff Credentials)**  
     - Apply if `onsite_service` is "true"  
     - Use `inspect(application_id, "F")` to validate staff credentials  

   - **Check C (Direct Settlement Documents)**  
     - Apply if `settlement_channel` is "direct"  
     - Use `inspect(application_id, "C")` to verify document number and validity  

   - **Check E (Data Processing Terms)**  
     - Apply if `data_access` is "personal"  
     - Use `inspect(application_id, "E")` to confirm purpose limitations and deletion terms  

3. **Decision Making**  
   - If all applicable checks pass: `approve`  
   - If any check fails: `request_changes`  

## Verification
- Confirm mandatory checks (A/B) are always executed  
- Validate conditional checks match attribute-based rules  
- Ensure no duplicate logic for A/B in this skill  

## Constraints / Guardrails
- **Mandatory**: Always-required checks (A/B) must precede conditional checks  
- **Attribute Dependency**: Conditional checks depend on at most two attributes  
- **No Overlap**: A/B logic is fully delegated to the shared skill  

## Output
- `check_id`: "D", "F", "C", or "E" (based on attributes)  
- `finding`: "valid" or "defective"  
- `evidence_id`: From inspect calls  
- `decision`: "approve" or "request_changes"
