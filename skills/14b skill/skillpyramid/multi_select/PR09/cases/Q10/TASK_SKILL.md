# Supplier Application Review Checks  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Attribute-based check evaluation for supplier application review with decision submission.  

## Possible Strategies  
1. Identify checks dependent on profile attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
2. Execute `inspect` calls for applicable checks.  
3. Aggregate findings and submit report with `approve`/`request_changes` decision.  

## Retrieved Lessons  
- Check applicability depends on up to two attributes (e.g., `data_access=personal` triggers check **E**).  
- `settlement_channel=direct` and `settlement_region=domestic` activate check **C**.  
- `onsite_service=true` activates check **F**.  
- `supplier_tier=standard` and `onsite_service=true` activate check **B**.  
- `settlement_region=domestic` activates check **A** (per multi-select-pr09-r17).  

## Execution Checklist  
1. **Identify applicable checks** based on current profile:  
   - **Check A**: `settlement_region=domestic` → Applicable.  
   - **Check B**: `supplier_tier=standard` **and** `onsite_service=true` → Applicable.  
   - **Check C**: `settlement_channel=direct` **and** `settlement_region=domestic` → Applicable.  
   - **Check E**: `data_access=personal` → Applicable.  
   - **Check F**: `onsite_service=true` → Applicable.  
   - **Check D**: `settlement_channel=platform` → Not applicable.  

2. **Inspect each applicable check**:  
   - Call `inspect("P1", "A")`, `inspect("P1", "B")`, `inspect("P1", "C")`, `inspect("P1", "E")`, `inspect("P1", "F")`.  
   - Record `finding` and `evidence_id` for each.  

3. **Compile findings**:  
   - If any finding is defective (e.g., `subject_identity_mismatch`, `onsite_qualification_invalid`), use `request_changes`.  
   - If all findings are `consistent`, use `approve`.  

4. **Submit report**:  
   ```json  
   {  
     "checks": [  
       {"check_id": "A", "finding": "consistent", "evidence_id": "M1"},  
       {"check_id": "B", "finding": "consistent", "evidence_id": "M2"},  
       {"check_id": "C", "finding": "direct_settlement_material_invalid", "evidence_id": "M3"},  
       {"check_id": "E", "finding": "data_terms_missing", "evidence_id": "M5"},  
       {"check_id": "F", "finding": "onsite_qualification_invalid", "evidence_id": "M6"}  
     ],  
     "decision": "request_changes"  
   }  
   ```  

## Cautions  
- Never assume check applicability from check names alone (e.g., "platform" in **D** does not imply applicability).  
- Strictly follow policy-defined attribute dependencies (e.g., check **B** requires both `supplier_tier=standard` and `onsite_service=true`).  
- Use exactly the `application_id` from the current profile (`P1`).  
- Reserve the final call for `submit_report`.  

Current observations and environment feedback always override this skill.