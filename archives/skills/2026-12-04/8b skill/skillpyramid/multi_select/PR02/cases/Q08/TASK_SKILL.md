# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine applicable checks for a supplier application based on attribute combinations, inspect required checks, and submit findings based on material validity. The organization's policy dictates that each check is a Boolean function of up to two attributes.

## Possible Strategies
1. **Attribute Evaluation**: Analyze the five public attributes to identify potential attribute pairs that may trigger specific checks
2. **Check Selection**: Apply checks based on attribute pairs:
   - Check A (Entity Identity): Always required
   - Check B (Account Ownership): Required if supplier_tier == premium
   - Check E (Data Processing Terms): Required if data_access == personal
   - Check D (Platform Payment Authorization): Required if settlement_channel == platform
   - Check F (Onsite Staff Credentials): Required if onsite_service == true
   - Check C (Direct Settlement Documents): Required if settlement_channel == direct
3. **Inspection Execution**: For each applicable check, perform `inspect(application_id, check_id)`
4. **Report Submission**: Submit a report with all applicable checks, their findings, and evidence IDs. Use `request_changes` if any applicable finding is defective; otherwise, approve.

## Retrieved Lessons
- **Check A** is always required (from multiple trajectories)
- **Check B** applies when `supplier_tier == premium` (observed in R01, R07, R09)
- **Check E** applies when `data_access == personal` (observed in R01, R07, R09)
- **Check D** applies when `settlement_channel == platform` (observed in R07, R09)
- **Check F** applies when `onsite_service == true` (observed in R01, R09)
- **Check C** applies when `settlement_channel == direct` (observed in R07)

## Execution Checklist
1. **Determine Applicability**:
   - Check A: Always applicable
   - Check B: supplier_tier is premium ✅
   - Check E: data_access is personal ✅
   - Check D: settlement_channel is platform ✅
   - Check F: onsite_service is false ❌
   - Check C: settlement_channel is platform ❌

2. **Inspect Applicable Checks**:
   - Inspect A: `inspect("P1","A")`
   - Inspect B: `inspect("P1","B")`
   - Inspect E: `inspect("P1","E")`
   - Inspect D: `inspect("P1","D")`

3. **Collect Findings**:
   - For each successful inspection, record `finding` and `evidence_id` from the tool response

4. **Submit Report**:
   - Use `submit_report("P1",{checks:[...],decision:"approve" or "request_changes"})`
   - Decision logic: Approve if all findings are consistent; request changes if any applicable finding is defective

## Cautions
- **Defective Findings**: Continue inspecting all applicable checks even after finding defects
- **Attribute Dependencies**: Each check depends on at most two attributes as per policy
- **No Merging**: Maintain distinct check rules; this framework only abstracts the selection process
- **Material Validity**: Defective material does not invalidate applicability (e.g., Check E was marked "consistent" despite potential defects)

Current observations and environment feedback always override this skill.