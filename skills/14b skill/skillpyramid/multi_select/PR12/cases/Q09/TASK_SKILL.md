# Supplier Application Review Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications by evaluating check applicability based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submitting findings  

## Possible Strategies  
1. Map profile attributes to applicable checks using policy definitions  
2. Execute inspect calls for each applicable check  
3. Compile findings and evidence from inspections  
4. Determine approval status based on material consistency  

## Retrieved Lessons  
- Check applicability depends on specific attribute combinations (e.g., data_access=personal triggers check E)  
- Platform settlement_channel requires check D validation  
- Onsite_service=false eliminates check F applicability  
- Check A/B may apply when data_access=personal (provisional)  
- Check C applies only for settlement_channel=direct (untested in current profile)  

## Execution Checklist  
1. **Evaluate profile attributes against check requirements**:  
   - **Check D (Platform payment authorization)**: Apply when `settlement_channel=platform` (current profile: platform → inspect)  
   - **Check E (Data processing terms)**: Apply when `data_access=personal` (current profile: personal → inspect)  
   - **Check A (Entity identity)**: Apply when `data_access=personal` (provisional → inspect)  
   - **Check B (Account ownership)**: Apply when `data_access=personal` (provisional → inspect)  
   - **Check F (Onsite staff credentials)**: Apply when `onsite_service=true` (current profile: false → skip)  
   - **Check C (Direct settlement documents)**: Apply when `settlement_channel=direct` (current profile: platform → skip)  

2. **For each applicable check**:  
   a. Call `inspect(application_id, check_id)` for **A, B, D, E**  
   b. Record `finding` and `evidence_id` from inspection results  

3. **Compile findings into report**:  
   - If any finding is defective (e.g., `platform_authorization_invalid`, `data_terms_missing`, `subject_identity_mismatch`, `account_owner_mismatch`), set `decision=request_changes`  
   - If all findings are consistent, set `decision=approve`  

4. **Submit report using `submit_report`**:  
   - Include **only** applicable checks (A, B, D, E) with their `finding` and `evidence_id`  
   - Ensure each check is included **exactly once** in the report  

## Cautions  
- **Never assume check applicability** based on check names (e.g., "Platform payment authorization" does not automatically apply for `settlement_channel=platform` without evidence)  
- **Always verify attribute-check mappings** against policy definitions (e.g., Check D applies only for platform settlements)  
- **Complete all applicable checks** even if defects are found (e.g., continue inspecting A/B/E even if D fails)  
- **Ensure each check is included exactly once** in the report (duplicate entries earn zero credit)  

Current observations and environment feedback always override this skill.