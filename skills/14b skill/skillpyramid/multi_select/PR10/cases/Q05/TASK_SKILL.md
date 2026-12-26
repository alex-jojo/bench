# Supplier Application Review Policy  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications using attribute-based check applicability and submit findings according to fixed organizational policy  

## Possible Strategies  
1. Identify applicable checks based on settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier attributes  
2. Use inspect tool for each applicable check  
3. Compile findings and evidence IDs  
4. Submit report with decision based on findings  

## Retrieved Lessons  
- Check applicability is determined by Boolean functions of up to two attributes (multi-select-pr10-r02)  
- Report submission must include all applicable checks with their findings and evidence (multi-select-pr10-r16)  
- Settlement_channel determines applicability of Checks C (direct) and D (platform) (multi-select-pr10-r04)  
- Onsite_service determines applicability of Check F (multi-select-pr10-r02)  
- Data_access determines applicability of Check E (multi-select-pr10-r09)  

## Execution Checklist  
1. **Determine applicable checks** based on current application attributes:  
   - **Check A**: Applicable if `supplier_tier` is **premium** (observed in R02, R04, R07).  
   - **Check B**: Applicable if `supplier_tier` is **premium** (observed in R02, R04, R07).  
   - **Check C**: Applicable if `settlement_channel` is **direct** (observed in R07).  
   - **Check D**: Applicable if `settlement_channel` is **platform** (not applicable here).  
   - **Check E**: Applicable if `data_access` is **personal** or **anonymous** (not applicable here, as `data_access` is **none**).  
   - **Check F**: Applicable if `onsite_service` is **true** (observed in R07).  

2. **For each applicable check**:  
   - Call `inspect(application_id, check_id)`  
   - Record `finding` and `evidence_id` from the response.  

3. **After all inspections**:  
   - If any finding is defective (e.g., `subject_identity_mismatch`, `onsite_qualification_invalid`), set `decision` to **request_changes**.  
   - Else, set `decision` to **approve**.  

4. **Call `submit_report` with**:  
   - `checks` array containing **only applicable checks** with their findings and evidence IDs.  
   - `decision` based on findings (approve or request_changes).  

## Cautions  
- Never assume check applicability based on check name alone (e.g., "Platform Payment Authorization" does not imply applicability for direct settlement).  
- Always use the `inspect` tool to determine material facts, even for checks inferred from attributes.  
- Must complete all applicable checks even if defects are found.  
- Report must contain **exactly one entry per applicable check** (no duplicates or omissions).  

Current observations and environment feedback always override this skill.