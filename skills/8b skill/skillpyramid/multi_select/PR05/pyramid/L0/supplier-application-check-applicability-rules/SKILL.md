---
name: supplier-application-check-applicability-rules
description: |
  Unified rules for determining applicability of checks based on supplier attributes
---

# Supplier Application Check Applicability Rules

## Purpose
Determines which checks (A-F) apply to a supplier application based on public attributes like settlement_channel, data_access, onsite_service, and supplier_tier.

## When to Use
- When evaluating a supplier application's compliance requirements
- When inspecting checks for applicability based on attribute combinations
- When submitting a review report with findings and evidence

## Inputs / Expected Context
- Application ID
- Public attributes: settlement_channel (direct/platform), data_access (none/anonymous/personal), onsite_service (true/false), supplier_tier (standard/premium), settlement_region (domestic/overseas)

## Workflow
1. **Check A (Entity Identity)**  
   - Always required (no attribute dependency)  
   - Verify applicant name matches credential  

2. **Check B (Account Ownership)**  
   - Required if entity IDs match (no attribute dependency)  
   - May depend on supplier_tier="premium" (unresolved)  

3. **Check C (Direct Settlement Documents)**  
   - Required if settlement_channel == "direct"  
   - Inapplicable if settlement_channel == "platform"  

4. **Check D (Platform Payment Authorization)**  
   - Required if settlement_channel == "platform"  
   - Inapplicable if settlement_channel == "direct"  

5. **Check E (Data Processing Terms)**  
   - Required if data_access == "personal"  
   - Inapplicable if data_access == "none" or "anonymous"  

6. **Check F (Onsite Staff Credentials)**  
   - Required if onsite_service == true  
   - Inapplicable if onsite_service == false  

7. **Additional Considerations**  
   - Check D may depend on settlement_region (unresolved)  
   - Check B may depend on supplier_tier (unresolved)  
   - Check E may depend on supplier_tier (unresolved)  

8. **Procedure**  
   - Inspect checks based on attribute values  
   - Submit report with findings and evidence IDs  
   - Use `request_changes` if any defective findings exist  

## Verification
- Confirm all applicable checks are inspected  
- Validate findings match attribute conditions  
- Ensure defective material triggers appropriate decision  

## Constraints / Guardrails
- Each check depends on at most two attributes  
- No dependency on material quality or IDs  
- Unresolved dependencies require further testing  

## Output
- List of applicable checks with findings and evidence IDs  
- Decision: approve (if all findings consistent) or request_changes (if defective findings exist)
