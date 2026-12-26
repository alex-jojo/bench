# Supplier Application Review Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications based on predefined checks (A-F) and submit a decision (approve/request_changes) based on inspection findings.  

## Possible Strategies  
1. Map each check to its relevant attributes using the fixed review policy  
2. Execute inspections in parallel if budget allows  
3. Prioritize checks based on profile attributes (data_access, settlement_channel, etc.)  

## Retrieved Lessons  
- From **multi-select-pr10-r04**: Anonymous data access requires verification of data processing terms (check E)  
- From **multi-select-pr10-r09**: Direct settlement channels (domestic) require document verification (check C)  
- From **multi-select-pr10-r02**: Premium tiers may require additional checks beyond standard attributes  

## Execution Checklist  
1. **Identify applicable checks** based on profile attributes:  
   - **Check A (Entity identity)**: Always required for premium tiers (r02, r10).  
   - **Check B (Account ownership)**: Always required for premium tiers (r02, r10).  
   - **Check C (Direct settlement documents)**: Required if `settlement_channel == "direct"` (r07, r10).  
   - **Check D (Platform payment authorization)**: Not applicable for `settlement_channel == "direct"` (r02, r04).  
   - **Check E (Data processing terms)**: Required if `data_access == "anonymous"` or `"personal"` (r09, r10).  
   - **Check F (Onsite staff credentials)**: Not applicable if `onsite_service == false` (r02, r07).  

2. **For each applicable check**:  
   - Call `inspect(application_id, check_id)`  
   - Record `finding` and `evidence_id` from the result  

3. **Compile findings**:  
   - If any finding is defective (e.g., `direct_settlement_material_invalid`, `data_terms_missing`), set decision to `request_changes`.  
   - Otherwise, set decision to `approve`.  

4. **Submit report**:  
   - Use `submit_report(application_id, report)` with all applicable checks and the decision.  

## Cautions  
- **Check applicability must be determined through inspection**, not assumptions (e.g., Check C may vary by trajectory).  
- **Budget constraints**: Only 12 calls allowed (including submission). Prioritize checks with high likelihood of applicability.  
- **Handle edge cases**:  
  - `data_access == "anonymous"` may require Check E (r09).  
  - `supplier_tier == "premium"` always triggers Checks A and B (r02, r10).  
  - `onsite_service == false` excludes Check F (r02).  

Current observations and environment feedback always override this skill.