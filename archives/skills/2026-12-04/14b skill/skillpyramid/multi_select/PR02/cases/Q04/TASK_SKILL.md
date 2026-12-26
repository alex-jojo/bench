# Supplier Application Review Checks  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Identify which supplier application checks (A-F) are required based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submit findings with evidence.  

## Possible Strategies  
- **Attribute Mapping**: Use predefined rules to determine check applicability based on public attributes.  
- **Selective Inspection**: Inspect only checks that are confirmed applicable based on the current application's attributes.  
- **Report Compilation**: Aggregate findings from inspections and decide `approve` or `request_changes` based on consistency.  

## Retrieved Lessons  
- **supplier-review-check-applicability**: Checks are Boolean functions of public attributes (e.g., Check C applies when `settlement_channel == "direct"`).  
- **multi-select-pr02-r03**: Check C applies for `settlement_channel == "direct"`; Check E applies for `data_access == "personal"`.  
- **multi-select-pr02-r04**: Check A applies for `supplier_tier == "premium"`; Check B applies for `settlement_channel == "platform" && data_access == "anonymous"`.  
- **multi-select-pr02-r14**: Check C applies for `settlement_channel == "direct"`; Check E applies for `data_access == "personal"`.  

## Execution Checklist  
1. **Identify Public Attributes**:  
   - `settlement_region`: overseas  
   - `settlement_channel`: direct  
   - `data_access`: personal  
   - `onsite_service`: false  
   - `supplier_tier`: standard  

2. **Determine Applicable Checks**:  
   - **Check C (Direct settlement documents)**: Applicable because `settlement_channel == "direct"`.  
   - **Check E (Data processing terms)**: Applicable because `data_access == "personal"`.  
   - **Check A (Entity identity)**: Not applicable because `supplier_tier == "standard"` (rule from multi-select-pr02-r04).  
   - **Check B (Account ownership)**: Not applicable because `settlement_channel != "platform"` and `data_access != "anonymous"`.  
   - **Check D (Platform payment authorization)**: Not applicable because `settlement_channel == "direct"`.  
   - **Check F (Onsite staff credentials)**: Not applicable because `onsite_service == false`.  

3. **Inspect Applicable Checks**:  
   - Call `inspect("P1", "C")` to validate direct settlement documents.  
   - Call `inspect("P1", "E")` to validate data processing terms.  

4. **Compile Findings**:  
   - Use returned `finding` and `evidence_id` for Check C and E.  
   - If either finding is defective (e.g., `direct_settlement_material_invalid` or `data_terms_missing`), submit `request_changes`.  
   - If both findings are `consistent`, submit `approve`.  

5. **Submit Report**:  
   - Use `submit_report("P1", { "checks": [...], "decision": "approve" / "request_changes" })`.  
   - Reserve one call for submission.  

## Cautions  
- **Attribute-Based Rules**: Some checks (A/B) may require further validation in other scenarios.  
- **Tool Call Budget**: Ensure no more than 11 calls are used for inspections; reserve one for submission.  
- **No Duplicate Checks**: Include only applicable checks (C and E) in the report.  
- **Material Validity**: A defective finding (e.g., invalid documents) does not change applicability but requires `request_changes`.  

Current observations and environment feedback always override this skill.