---
name: supplier-application-review-rules
description: |
  Unified rules for determining applicability of supplier application checks based on public attributes
---

# Supplier Application Review Rules

## Purpose
Determine which checks (A-F) apply to supplier applications based on public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## When to Use
- When reviewing supplier applications
- When evaluating check applicability based on attribute combinations
- When deciding whether to approve or request changes

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Historical inspection results for checks A-F
- Policy requiring checks to depend on at most two public attributes

## Workflow
1. **Check A (Entity Identity)**  
   - Always required (no attribute dependency observed)  
   - Inspect if applicant name matches credential (material defect does not affect applicability)

2. **Check B (Account Ownership)**  
   - Required if `supplier_tier == "premium"`  
   - Required if `settlement_region == "overseas"` (observed in R07)  
   - Always required (inferred from R02, R06, R10)  

3. **Check C (Direct Settlement Documents)**  
   - Required if `settlement_channel == "direct"`  
   - Not applicable if `settlement_channel == "platform"` (observed in R08, R12)  

4. **Check D (Platform Payment Authorization)**  
   - Required if `settlement_channel == "platform"`  
   - Not applicable if `settlement_channel == "direct"` (observed in R08, R12)  
   - May depend on `settlement_region` or `data_access` (unresolved)  

5. **Check E (Data Processing Terms)**  
   - Required if `data_access != "none"` (i.e., "anonymous" or "personal")  
   - Required if `supplier_tier == "premium"` (observed in R09)  
   - Not applicable if `data_access == "none"` (observed in R01, R03)  

6. **Check F (Onsite Staff Credentials)**  
   - Required if `onsite_service == true`  
   - Not applicable if `onsite_service == false` (observed in R03, R12)  

7. **Procedure**:  
   - Inspect checks based on attribute values  
   - Use `inspect(application_id, check_id)` for applicable checks  
   - Submit report with findings and evidence IDs  
   - Use `approve` if all applicable checks pass; otherwise, `request_changes`  

## Verification
- Confirm checks are inspected based on attribute values  
- Validate findings match inspection results  
- Ensure no defective material affects applicability decisions  

## Constraints / Guardrails
- Checks depend on at most two public attributes  
- Single example cannot establish universal rules  
- Policy independence: checks are not tied to material quality or IDs  
- Unresolved dependencies (e.g., Check D's `settlement_region` dependency) require further validation  

## Output
- List of applicable checks with findings and evidence IDs  
- Decision: `approve` or `request_changes`  
- Evidence of material defects (if applicable)
