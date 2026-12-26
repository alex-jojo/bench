# Supplier Application Check Execution  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Determine which supplier application checks (A-F) are required based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submit findings with evidence.  

## Possible Strategies  
1. **Attribute Mapping**: Use predefined rules to determine check applicability (e.g., Check C applies when `settlement_channel == "direct"`).  
2. **Selective Inspection**: Call `inspect(application_id, check_id)` only for applicable checks identified via attribute mapping.  
3. **Report Compilation**: Aggregate findings and evidence from inspections, then decide `approve` or `request_changes` based on consistency.  

## Retrieved Lessons  
- **supplier-review-check-applicability**: Checks are Boolean functions of up to two public attributes.  
- **multi-select-pr02-r04**: Check C applies when `settlement_channel == "direct"`; Check F applies when `onsite_service == true`.  
- **multi-select-pr02-r06**: Checks A/B may be universally required, but no attribute triggers were confirmed.  

## Execution Checklist  
1. **Identify Public Attributes**:  
   - `settlement_region`: domestic  
   - `settlement_channel`: direct  
   - `data_access`: none  
   - `onsite_service`: true  
   - `supplier_tier`: standard  

2. **Determine Applicable Checks**:  
   - **Check C**: `settlement_channel == "direct"` → **Applicable**  
   - **Check F**: `onsite_service == true` → **Applicable**  
   - **Check E**: `data_access == "none"` → **Inapplicable**  
   - **Check D**: `settlement_channel == "direct"` → **Inapplicable**  
   - **Check A/B**: No clear attribute triggers → **Inapplicable** (per multi-select-pr02-r04 and R03)  

3. **Inspect Applicable Checks**:  
   - Call `inspect("P1", "C")` → Returns finding (e.g., `direct_settlement_material_invalid` or `consistent`) and evidence_id.  
   - Call `inspect("P1", "F")` → Returns finding (e.g., `onsite_qualification_invalid` or `consistent`) and evidence_id.  

4. **Submit Report**:  
   - Include checks C and F with their findings and evidence IDs.  
   - **Decision**:  
     - `approve` if both findings are `consistent`.  
     - `request_changes` if either finding is defective (e.g., `direct_settlement_material_invalid` or `onsite_qualification_invalid`).  

## Cautions  
- **Budget Constraints**: Reserve one call for `submit_report` to avoid exceeding the 12-call limit.  
- **Attribute-Based Rules**: Do not assume checks A/B are universally required (no attribute triggers confirmed).  
- **Defective Material**: A defective finding (e.g., invalid documents) requires `request_changes`, even if other checks are consistent.  
- **Unconfirmed Rules**: Check F’s applicability may depend on `supplier_tier` (per R17), but current tier is `standard` → no evidence to confirm.  

Current observations and environment feedback always override this skill.