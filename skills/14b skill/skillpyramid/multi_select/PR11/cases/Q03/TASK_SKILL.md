# Supplier Application Check Eligibility  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Determine which of the six checks (A-F) are applicable to the current supplier application based on the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  

## Possible Strategies  
1. Map each check to its triggering attributes using the fixed organizational policy  
2. Inspect each applicable check using the inspect tool  
3. Compile findings and evidence from inspections  
4. Submit report with decision based on findings  

## Retrieved Lessons  
- The supplier-review-policy-based-on-public-attributes methodology confirms checks are Boolean functions of up to two attributes  
- Multi-select-pr11-r10 shows that checks D, E, and F are typically applicable when settlement_channel=platform, data_access=personal, and onsite_service=true  
- Multi-select-pr11-r12 suggests checks A and B may depend on supplier_tier=premium  

## Execution Checklist  
1. **Identify applicable checks based on public attributes**:  
   - **Check A (Entity identity)**: Apply if `settlement_region = "domestic"` (current: domestic) and/or `supplier_tier = "premium"` (current: premium).  
   - **Check B (Account ownership)**: Apply if `supplier_tier = "premium"` (current: premium).  
   - **Check D (Platform payment authorization)**: Apply if `settlement_channel = "platform"` (current: platform).  
   - **Check E (Data processing terms)**: Apply if `data_access = "personal"` (current: personal).  
   - **Check F (Onsite staff credentials)**: Apply if `onsite_service = true` (current: true).  
   - **Check C (Direct settlement documents)**: Skip, as `settlement_channel = "platform"` (not "direct").  

2. **For each applicable check**:  
   a. Call `inspect(application_id, check_id)`  
   b. Record `finding` and `evidence_id` from the response  

3. **Decision logic**:  
   - Use `approve` if all applicable checks have `finding = "consistent"`.  
   - Use `request_changes` if any finding is defective (e.g., `subject_identity_mismatch`, `onsite_qualification_invalid`).  

4. **Submit report**:  
   - Include all applicable checks with their `finding` and `evidence_id`.  
   - Reserve one call for `submit_report`.  

## Cautions  
- Never assume check applicability based on check names alone (e.g., Check A/B may not apply even with premium tier).  
- Always verify against the fixed policy using public attributes.  
- Complete all applicable checks even if a defect is found.  
- Use the 12-call budget efficiently, reserving one call for submission.  

Current observations and environment feedback always override this skill.