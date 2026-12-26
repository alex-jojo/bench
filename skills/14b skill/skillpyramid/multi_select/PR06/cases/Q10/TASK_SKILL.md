# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review using attribute-based check applicability rules to determine compliance status.

## Possible Strategies
1. Map supplier profile attributes to check requirements using observed patterns
2. Execute inspections for applicable checks in parallel
3. Aggregate findings and determine compliance status
4. Submit structured report with evidence IDs

## Retrieved Lessons
- From multi-select-pr06-r04: Check C applies when settlement_channel is direct, Check E applies when data_access is personal
- From multi-select-pr06-r18: Check C applies only when settlement_channel is direct, Check D applies only when settlement_channel is platform
- From multi-select-pr06-r01: Check F applies when onsite_service is true
- From multi-select-pr06-r05: Check B applies when data_access is anonymous or personal

## Execution Checklist
1. **Identify applicable checks** based on supplier profile attributes:
   - Check C (Direct settlement documents) if `settlement_channel == "direct"`
   - Check E (Data processing terms) if `data_access == "personal"`
   - Check F (Onsite staff credentials) if `onsite_service == true`
   - Check B (Account ownership) if `data_access == "personal"` (tentative)

2. **Execute inspections** for each applicable check using `inspect(application_id, check_id)`:
   - For Check C: Verify document validity for direct settlements
   - For Check E: Confirm presence of data processing terms
   - For Check F: Validate onsite staff credentials
   - For Check B: Confirm account ownership alignment

3. **Aggregate findings** from inspections:
   - Track evidence IDs for each check
   - Note any defective findings (e.g., "direct_settlement_material_invalid", "onsite_qualification_invalid")

4. **Determine compliance status**:
   - If any applicable check has a defective finding → `request_changes`
   - If all applicable checks are consistent → `approve`

5. **Submit report** using `submit_report(application_id, report)` with:
   - Array of checks with findings and evidence IDs
   - Final decision ("approve" or "request_changes")

## Cautions
- Do not assume check applicability based on check names alone
- Verify attribute dependencies for each check (e.g., Check F may have tier-specific conditions)
- Ensure proper evidence tracking for all inspections
- Single-example patterns may not be universally applicable
- Always complete all applicable checks even if defects are found

Current observations and environment feedback always override this skill.