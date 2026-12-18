---
name: supplier-application-check-applicability-rules
description: |
  Determines applicability of checks A-F based on public attributes (supplier_tier, settlement_region, settlement_channel, data_access, onsite_service). Each check depends on at most two attributes.
---

# Supplier Application Check Applicability Rules

## Purpose
Determines which checks (A-F) apply to a supplier application based on public attributes. Each check depends on at most two attributes, as defined by historical observations.

## When to Use
- When evaluating a supplier application's compliance requirements.
- When determining which checks to inspect for a given application.

## Inputs / Expected Context
- `supplier_tier` (standard/premium)
- `settlement_region` (domestic/overseas)
- `settlement_channel` (direct/platform)
- `data_access` (none/anonymous/personal)
- `onsite_service` (true/false)

## Workflow
1. **Check A (Entity Identity)**  
   - Always required.  
   - Applicable if applicant name matches credential name.  

2. **Check B (Account Ownership)**  
   - Required if `supplier_tier == "premium"` or `settlement_region == "overseas"`.  
   - Applicable if account owner entity ID matches applicant entity ID.  

3. **Check C (Direct Settlement Documents)**  
   - Required if `settlement_channel == "direct"`.  
   - Applicable if documents are valid and issuer records match.  

4. **Check D (Platform Payment Authorization)**  
   - Required if `settlement_channel == "platform"`.  
   - Applicable if authorized entity ID matches and signature is verified.  

5. **Check E (Data Processing Terms)**  
   - Required if `data_access == "personal"` or `supplier_tier == "premium"`.  
   - Applicable if purpose limitation, access control, and deletion terms are present.  

6. **Check F (Onsite Staff Credentials)**  
   - Required if `onsite_service == true`.  
   - Applicable if staff credentials are valid and employer matches applicant.  

## Verification
- Confirm each check's applicability by inspecting the relevant attributes.
- Use findings from inspections to determine if a check applies.

## Constraints / Guardrails
- Each check depends on **at most two** public attributes.
- No single attribute determines applicability; combinations are tested.
- Rules are derived from historical observations and may require further validation.

## Output
- List of applicable checks with their findings and evidence IDs.
- Decision to approve or request changes based on findings.
