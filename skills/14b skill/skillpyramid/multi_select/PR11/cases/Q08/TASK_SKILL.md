# Supplier Application Check Eligibility  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Determine which of the six supplier application checks (A-F) are applicable based on the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier), then execute inspections and compile findings for a review report.  

## Possible Strategies  
1. **Attribute Mapping**: Use the fixed review policy to map each check to its relevant attributes based on observed patterns.  
2. **Conditional Inspection**: Execute `inspect()` for checks that match the supplier's profile attributes.  
3. **Findings Compilation**: Collect findings and evidence IDs from inspections.  
4. **Decision Logic**: Approve if all applicable checks are consistent; request changes if any finding is defective.  

## Retrieved Lessons  
- **supplier-review-policy-based-on-public-attributes**:  
  - Check E applies when `data_access != "none"` (confirmed for "personal").  
  - Check D applies when `settlement_channel == "platform"`.  
  - Check F applies when `onsite_service == true` (not applicable here).  
  - Check C applies when `settlement_channel == "direct"` (not applicable here).  
  - Check A/B applicability is unresolved but may depend on `supplier_tier == "premium"` (current profile).  

- **multi-select-pr11-r15**:  
  - Check B may apply when `supplier_tier == "premium"` (current profile).  
  - Check E applies when `data_access == "personal"` (current profile).  
  - Check D applies when `settlement_channel == "platform"` (current profile).  

- **multi-select-pr11-r12**:  
  - Check B may apply when `supplier_tier == "premium"` (current profile).  
  - Check E applies when `data_access == "personal"` (current profile).  

## Execution Checklist  
1. **Identify Applicable Checks**:  
   - **Check D**: `settlement_channel == "platform"` → **Applicable**.  
   - **Check E**: `data_access == "personal"` → **Applicable**.  
   - **Check B**: `supplier_tier == "premium"` → **Hypothetically applicable** (requires inspection).  
   - **Check A**: No confirmed rule for `settlement_region == "overseas"` and `settlement_channel == "platform"` → **Uninspected** (may require inspection if policy allows).  

2. **Execute Inspections**:  
   - Call `inspect("P1", "D")` for Platform payment authorization.  
   - Call `inspect("P1", "E")` for Data processing terms.  
   - Call `inspect("P1", "B")` for Account ownership (if policy allows).  
   - Call `inspect("P1", "A")` for Entity identity (if policy allows).  

3. **Compile Findings**:  
   - Use returned `finding` and `evidence_id` for each applicable check.  
   - If any finding is defective (e.g., `platform_authorization_invalid`, `data_terms_missing`), set decision to `request_changes`.  

4. **Submit Report**:  
   - Include all inspected checks with findings and evidence IDs.  
   - Use `submit_report("P1", { "checks": [...], "decision": "approve" / "request_changes" })`.  

## Cautions  
- **Do not assume check applicability** based on check names (e.g., Check A/B may not apply to this profile).  
- **Follow the fixed review policy** strictly, even if intuitive expectations suggest otherwise.  
- **Inspect all checks** that may apply based on attribute conditions, even if rules are provisional.  
- **Budget Constraints**: Use 12 calls wisely—reserve one for final submission.  

Current observations and environment feedback always override this skill.