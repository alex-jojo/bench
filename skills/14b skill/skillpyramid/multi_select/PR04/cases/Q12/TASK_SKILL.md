# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) to determine applicable checks (A-F), inspect them, and submit findings.

## Possible Strategies
1. Use attribute-based rules from retrieved skills to determine applicable checks
2. Inspect each applicable check using the `inspect` tool
3. Compile findings and evidence IDs
4. Submit report with `approve` if all findings are consistent, else `request_changes`

## Retrieved Lessons
- **multi-select-pr04-r20**: 
  - Check C only required when `settlement_channel == direct`
  - Check D required when `settlement_channel == platform`
  - Check E required when `data_access != none`
  - Check F required when `onsite_service == true`
- **multi-select-pr04-r10**: 
  - Check A/B may depend on `data_access` and `supplier_tier`
  - Check D may depend on `settlement_region` and `settlement_channel`
- **multi-select-pr04-r19**: 
  - Check A/B may be universally required regardless of attributes

## Execution Checklist
1. **Identify public attributes**:
   - `settlement_region`: domestic
   - `settlement_channel`: platform
   - `data_access`: none
   - `onsite_service`: true
   - `supplier_tier`: standard

2. **Determine applicable checks**:
   - **Check D (Platform payment authorization)**: Required because `settlement_channel == platform`
   - **Check F (Onsite staff credentials)**: Required because `onsite_service == true`
   - **Check A/B**: Unresolved dependency on `data_access` and `supplier_tier` (data_access is none, supplier_tier is standard)
   - **Check C/E**: Not required (`settlement_channel != direct`, `data_access == none`)

3. **Inspect applicable checks**:
   - Call `inspect("P1", "D")` to verify platform payment authorization
   - Call `inspect("P1", "F")` to verify onsite staff credentials

4. **Compile findings**:
   - Use `finding` and `evidence_id` from each inspection
   - If any finding is defective (e.g., `platform_authorization_invalid` or `onsite_qualification_invalid`), submit `request_changes`

5. **Submit report**:
   - Include only applicable checks (D and F)
   - Use `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`

## Cautions
- **Check A/B**: No clear attribute rules confirmed; may require additional data
- **Check D**: Confirmed required for `platform` channel, but dependency on `settlement_region` remains unresolved
- **Check F**: Confirmed required for `onsite_service == true`
- **Budget**: Use 12 calls efficiently (2 for inspection, 1 for submission)
- **Report**: Only include checks determined as applicable; duplicates earn zero credit

Current observations and environment feedback always override this skill.