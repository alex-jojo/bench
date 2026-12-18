# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attribute combinations, inspecting required evidence, and submitting a review decision (approve/request_changes) based on findings.

## Possible Strategies
1. Determine applicable checks using attribute combinations (settlement_channel, data_access, supplier_tier, onsite_service, settlement_region)
2. Inspect each applicable check to gather findings and evidence IDs
3. Analyze inspection results to identify defects
4. Submit a report with all applicable checks and decision

## Retrieved Lessons
- Use attribute-based logic to determine check applicability (max 2 attributes per check)
- Inspect all applicable checks even if defects are found
- Submit report with findings and evidence IDs for each inspected check

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check D (Platform payment authorization) applies because settlement_channel is platform
   - Check E (Data processing terms) applies because data_access is anonymous
   - Check F (Onsite staff credentials) applies because onsite_service is true

2. **Inspect Applicable Checks**:
   - Call `inspect("P1", "D")` to verify platform authorization
   - Call `inspect("P1", "E")` to confirm data processing terms
   - Call `inspect("P1", "F")` to validate onsite staff credentials

3. **Collect Findings**:
   - Record `finding` and `evidence_id` from each inspection result

4. **Submit Report**:
   - If any finding is defective (e.g., platform_authorization_invalid), use `request_changes`
   - If all findings are consistent, use `approve`
   - Include all applicable checks with their findings and evidence IDs

## Cautions
- Only apply checks based on explicit attribute combinations from the policy
- Complete all applicable checks even if defects are found
- Do not assume requirements beyond provided policy and observation

Current observations and environment feedback always override this skill.