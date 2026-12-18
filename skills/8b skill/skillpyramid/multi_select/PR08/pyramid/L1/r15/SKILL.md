---
name: supplier-checks-applicability
description: |
  Determines applicability of checks for supplier applications by reusing mandatory checks A and B
---

# Supplier Application Check Applicability Rules with Reuse

## Purpose
Provides rules to determine applicability of checks for supplier applications, reusing mandatory checks A and B from a lower-level skill.

## When to Use
- When evaluating check applicability based on settlement_region, settlement_channel, data_access, and supplier_tier
- When requiring conditional checks for platform payments (D), data processing (E), and settlement documents (C)

## Inputs / Expected Context
- Application ID
- Settlement_region (domestic/overseas)
- Settlement_channel (direct/platform)
- Data_access (none/anonymous/personal)
- Supplier_tier (standard/premium)
- Onsite_service (true/false)

## Workflow
1. **Mandatory Checks (A and B)**  
   [reuse skill: always-required-checks-a-b | when: always required | provides: entity identity (A) and account ownership (B)]  
   - Automatically apply checks A and B for all applications.  

2. **Conditional Checks**  
   - **Check D (Platform payment authorization)**  
     - Inspect if `settlement_channel` is **platform**.  
     - Use `inspect(application_id, "D")` to verify authorizing entity and signature.  

   - **Check E (Data processing terms)**  
     - Inspect if `data_access` is **not none** (i.e., **anonymous** or **personal**).  
     - Use `inspect(application_id, "E")` to confirm purpose limitations and access controls.  

   - **Check C (Direct settlement documents)**  
     - Inspect if `settlement_channel` is **direct**.  
     - Use `inspect(application_id, "C")` to verify document number and validity.  

   - **Check F (Onsite staff credentials)**  
     - Inspect if `onsite_service` is **true**.  
     - Use `inspect(application_id, "F")` to validate staff credentials.  

3. **Submit Report**  
   - Include findings for all applicable checks with evidence IDs.  
   - Use `approve` if all applicable checks pass; otherwise, use `request_changes`.  

## Verification
- Confirm mandatory checks A and B are always applied.  
- Validate conditional checks are triggered based on settlement_channel, data_access, and onsite_service.  

## Constraints / Guardrails
- **Mandatory Checks**: A and B are always required, independent of other attributes.  
- **Conditional Checks**: Only apply when their trigger conditions are met.  
- **No Attribute Dependencies**: Applicability of A and B is not tied to settlement_region or other attributes.  

## Output
- Findings for all applicable checks with evidence IDs from successful inspections.  
- Decision: `approve` or `request_changes` based on findings.
