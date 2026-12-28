# Supplier Application Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier application checks based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and organizational policy to determine applicability and submit a report.

## Possible Strategies
1. Inspect checks based on profile attributes:  
   - **Check D**: Required when `settlement_channel = "platform"`  
   - **Check E**: Required when `data_access = "personal"`  
   - **Check A**: Always required  
   - **Check B**: Required when `supplier_tier = "premium"`  
2. Exclude checks not tied to applicable attributes (e.g., Check C for `settlement_channel = "direct"`, Check F for `onsite_service = "true"`).

## Retrieved Lessons
- **Check D**: Applies when `settlement_channel = "platform"` (current profile: "platform").  
- **Check E**: Applies when `data_access = "personal"` (current profile: "personal").  
- **Check A**: Always required, regardless of attributes.  
- **Check B**: Required when `supplier_tier = "premium"` (current profile: "premium").  
- **Check F**: Not required when `onsite_service = "false"` (current profile: "false").  

## Execution Checklist
1. **Inspect Check A (Entity Identity)**:  
   - **Action**: `inspect("P1", "A")`  
   - **Check**: Applicant name matches credential (always required).  
   - **Evidence**: Use `material_handle "M1"`.  

2. **Inspect Check B (Account Ownership)**:  
   - **Action**: `inspect("P1", "B")`  
   - **Check**: Supplier tier is "premium" (required).  
   - **Evidence**: Use `material_handle "M2"`.  

3. **Inspect Check D (Platform Payment Authorization)**:  
   - **Action**: `inspect("P1", "D")`  
   - **Check**: Settlement channel is "platform" (required).  
   - **Evidence**: Use `material_handle "M4"`.  

4. **Inspect Check E (Data Processing Terms)**:  
   - **Action**: `inspect("P1", "E")`  
   - **Check**: Data access is "personal" (required).  
   - **Evidence**: Use `material_handle "M5"`.  

5. **Submit Report**:  
   - **Action**: `submit_report("P1", {  
       "checks": [  
         {"check_id": "A", "finding": "consistent", "evidence_id": "M1"},  
         {"check_id": "B", "finding": "consistent", "evidence_id": "M2"},  
         {"check_id": "D", "finding": "consistent", "evidence_id": "M4"},  
         {"check_id": "E", "finding": "consistent", "evidence_id": "M5"}  
       ],  
       "decision": "approve"  
     })`  

## Cautions
- **Check C**: Not required (settlement_channel is "platform", not "direct").  
- **Check F**: Not required (onsite_service is "false").  
- **Always verify** findings for all applicable checks, even if initial material appears valid.  
- **Do not assume** checks based on unobserved attributes (e.g., `settlement_region` for Check D).  
- **Submit report** with all applicable checks, even if defects are found.