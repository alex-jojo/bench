# Supplier Application Check Eligibility

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which checks (A-F) apply to the current supplier application based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier). Submit a report with findings and a decision.

## Possible Strategies
1. **Attribute Mapping**: Map each check to its attribute conditions using observed patterns:
   - Check C: settlement_channel == "direct"
   - Check D: settlement_channel == "platform"
   - Check E: data_access != "none"
   - Check F: onsite_service == "true"
   - Check A/B: provisional rules based on settlement_region (domestic) and data_access (anonymous)

2. **Conditional Inspection**: Use `inspect()` for checks matching attribute conditions.

3. **Decision Logic**: 
   - `approve` if all applicable checks are consistent
   - `request_changes` if any finding is defective

## Retrieved Lessons
- **supplier-review-policy-based-on-public-attributes**: Methodology for determining check applicability via public attributes
- **multi-select-pr11-r10**: Check applicability for anonymous data access and direct settlement channels
- **multi-select-pr11-r15**: Provisional rules for check E (data_access: personal) and check F (onsite_service: true)
- **multi-select-pr11-r16**: Rules for check E (data_access: personal) and check F (onsite_service: true)

## Execution Checklist
1. **Identify Attributes**: 
   - settlement_region: domestic
   - settlement_channel: direct
   - data_access: anonymous
   - onsite_service: false
   - supplier_tier: premium

2. **Check Applicability**:
   - **Check A**: Apply if settlement_region is domestic (provisional)
   - **Check B**: Apply if data_access != none (provisional)
   - **Check C**: Apply if settlement_channel is direct
   - **Check D**: Apply if settlement_channel is platform (not applicable here)
   - **Check E**: Apply if data_access != none
   - **Check F**: Apply if onsite_service is true (not applicable here)

3. **Inspect Applicable Checks**:
   - Call `inspect("P1", "A")`
   - Call `inspect("P1", "B")`
   - Call `inspect("P1", "C")`
   - Call `inspect("P1", "E")`

4. **Compile Findings**:
   - Collect findings and evidence IDs from inspections

5. **Decision**:
   - If all findings are consistent: `approve`
   - If any finding is defective: `request_changes`

6. **Submit Report**:
   - Call `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`

## Cautions
- Do not assume checks apply based on check names alone; strictly follow attribute-based conditions.
- Ensure all applicable checks are inspected even if material defects are found.
- The rules for checks A and B are provisional and may require further validation.

Current observations and environment feedback always override this skill.