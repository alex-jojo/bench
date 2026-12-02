# Supplier Application Review Checks  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Supplier application review with attribute-based check applicability determination  

## Possible Strategies  
1. Map attributes to applicable checks using the organization's fixed policy  
2. Execute all applicable checks using `inspect()` function  
3. Compile findings and evidence from inspections  
4. Submit final report with approval decision  

## Retrieved Lessons  
- **supplier-review-check-applicability**: Each check applies based on specific attribute combinations (e.g., `data_access=personal` triggers Check E).  
- **multi-select-pr02-r06**: `onsite_service=true` requires Check F; `data_access=personal` requires Check E.  
- **multi-select-pr02-r04**: `settlement_channel=direct` and `settlement_region=domestic` require Check C.  

## Execution Checklist  
1. **Identify applicable checks** based on current attributes:  
   - **Check C** (`settlement_channel=direct` and `settlement_region=domestic`) → Apply.  
   - **Check E** (`data_access=personal`) → Apply.  
   - **Check F** (`onsite_service=true`) → Apply.  
   - **Check A/B/D**: No attribute match (e.g., `supplier_tier=standard`, `settlement_channel=direct`, `data_access=personal`). Exclude unless policy mandates universal inspection.  

2. **Execute inspections** for applicable checks:  
   - Call `inspect("P1", "C")`, `inspect("P1", "E")`, `inspect("P1", "F")`.  
   - Record `finding` and `evidence_id` for each.  

3. **Compile findings**:  
   - If any finding is defective (e.g., `direct_settlement_material_invalid`, `onsite_qualification_invalid`, `data_terms_missing`), use `request_changes`.  
   - If all findings are `consistent`, use `approve`.  

4. **Submit report**:  
   - Include only applicable checks (C, E, F) with their findings and evidence IDs.  
   - Use `submit_report("P1", { "checks": [...], "decision": "approve" / "request_changes" })`.  

## Cautions  
- **Budget constraint**: Ensure ≤12 calls (3 inspections + 1 submission).  
- **Defective material**: Request changes even if other checks pass.  
- **Attribute-based rules**: Follow fixed policy (e.g., Check C only for direct+domestic).  
- **Unresolved checks**: Do not inspect A/B/D unless attributes explicitly trigger them.  

Current observations and environment feedback always override this skill.