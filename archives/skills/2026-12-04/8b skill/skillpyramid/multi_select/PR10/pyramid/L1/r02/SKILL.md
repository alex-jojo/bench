---
name: multi-select-pr10-r02
description: |
  Supplier Application Review Rules with Check C Reuse
---

# Supplier Application Review Rules with Check C Reuse

## Purpose
Applies review rules to determine applicable checks for supplier applications, with specific reuse of direct settlement document verification.

## When to Use
- When evaluating supplier applications with attributes affecting check applicability
- Specifically when `settlement_channel == "direct"` for Check C

## Inputs / Expected Context
- Application ID for inspection
- Five public attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier

## Workflow
1. **Check A (Entity identity)**  
   - Verify applicant name matches credential name.  
   - [reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: Direct settlement document verification]  

2. **Check B (Account ownership)**  
   - Compare applicant's entity ID with account owner's entity ID.  

3. **Check C (Direct settlement documents)**  
   - When `settlement_channel == "direct"`, inspect documents using:  
     ```text
     [reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: Direct settlement document verification]
     ```  
   - Validate document number, issuer verification, and validity on application date.  

4. **Check D (Platform payment authorization)**  
   - When `settlement_channel == "platform"`, verify authorizing entity and signature.  

5. **Check E (Data processing terms)**  
   - When `data_access == "personal"`, confirm purpose limitations, access controls, and deletion terms.  

6. **Check F (Onsite staff credentials)**  
   - When `onsite_service == true`, validate staff credentials.  

7. **Submit Report**  
   - Include all applicable checks with findings and evidence IDs.  
   - Use `submit_report(application_id, report)` with `decision == "approve"` if all findings are consistent.  

## Verification
- Confirm checks are applied based on attribute conditions.  
- Validate reuse references trigger correctly for `settlement_channel == "direct"`.  
- Ensure findings match inspection results for each check.  

## Constraints / Guardrails
- Only apply checks when their conditions are met.  
- Reuse `check-direct-settlement-documents` exclusively for `settlement_channel == "direct"`.  
- Do not apply platform-specific checks for direct settlements.  

## Output
- Report with applicable checks, findings, and evidence IDs.  
- Decision: "approve" if all findings are consistent, "request_changes" if defects are found.
