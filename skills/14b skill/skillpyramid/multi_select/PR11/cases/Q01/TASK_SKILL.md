# Supplier Application Check Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier review check selection based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and fixed review policy.

## Possible Strategies
1. Map checks to attributes using observed patterns:
   - Check C: settlement_channel == "direct"
   - Check D: settlement_channel == "platform"
   - Check E: data_access != "none"
   - Check F: onsite_service == "true"
   - Check A/B: unresolved (may depend on supplier_tier or other attributes)

2. Execute inspections for applicable checks using inspect() function.

3. Compile findings and make decision using submit_report() function.

## Retrieved Lessons
- **supplier-review-policy-based-on-public-attributes**: Establishes that checks are Boolean functions of up to two attributes
- **multi-select-pr11-r15**: Confirmed Check F applies when onsite_service is true, Check E applies when data_access is anonymous, Check D applies when settlement_channel is platform
- **multi-select-pr11-r05**: Confirmed Check D applies when settlement_channel is platform, Check E applies when data_access is anonymous
- **multi-select-pr11-r07**: Confirmed Check F applies when onsite_service is true, Check E does not apply when data_access is none
- **multi-select-pr11-r09**: Confirmed Check D applies when settlement_channel is platform, Check E applies when data_access is anonymous

## Execution Checklist
1. **Attribute Identification**: Confirm application profile:
   - settlement_region: overseas
   - settlement_channel: platform
   - data_access: anonymous
   - onsite_service: true
   - supplier_tier: standard

2. **Check Applicability Mapping**:
   - **Check D**: settlement_channel == "platform" → Applicable
   - **Check E**: data_access == "anonymous" → Applicable
   - **Check F**: onsite_service == "true" → Applicable
   - **Check C**: settlement_channel == "direct" → Not applicable
   - **Check A/B**: No confirmed dependency on current attributes → Not applicable

3. **Conditional Inspection**:
   - Call `inspect("P1", "D")` for Platform payment authorization
   - Call `inspect("P1", "E")` for Data processing terms
   - Call `inspect("P1", "F")` for Onsite staff credentials

4. **Findings Compilation**:
   - Collect findings and evidence IDs from inspections
   - Verify consistency of findings

5. **Decision Logic**:
   - If all applicable checks (D, E, F) are consistent → approve
   - If any finding is defective → request_changes

6. **Report Submission**:
   - Use `submit_report("P1", {checks: [...], decision: "approve" / "request_changes"})`

## Cautions
- **Check A/B**: No confirmed attribute dependencies; avoid assuming applicability
- **Check C**: Not applicable for platform settlement channel
- **Check E**: Only applies when data_access is anonymous or personal
- **Check F**: Only applies when onsite_service is true
- **Unresolved Cases**: Check A/B dependencies require additional data validation
- **Defective Material**: Inspecting defective material still earns reward points but requires proper reporting

Current observations and environment feedback always override this skill.