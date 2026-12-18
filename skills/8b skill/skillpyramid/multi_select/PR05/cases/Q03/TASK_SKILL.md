# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-based supplier review to determine applicable checks, inspect materials, and submit findings based on policy rules.

## Possible Strategies
1. Determine applicable checks using attribute combinations (settlement_channel, data_access, onsite_service, supplier_tier, settlement_region)
2. Inspect required materials for each applicable check
3. Document findings and evidence IDs
4. Submit comprehensive review report with approve/request_changes decision

## Retrieved Lessons
- Use attribute-based logic to determine check applicability (max 2 attributes per check)
- Inspect all applicable checks regardless of initial findings
- Submit report with all applicable checks and evidence IDs

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check D (Platform payment authorization) applies because settlement_channel is platform
   - Check E (Data processing terms) applies because data_access is personal
   - Check F (Onsite staff credentials) applies because onsite_service is true

2. **Inspect Materials**:
   - Call `inspect("P1", "D")` to verify platform payment authorization
   - Call `inspect("P1", "E")` to check data processing terms
   - Call `inspect("P1", "F")` to validate onsite staff credentials

3. **Collect Findings**:
   - Record `finding` and `evidence_id` from each inspection result

4. **Submit Report**:
   - Call `submit_report("P1", {checks: [D, E, F findings], decision: approve/request_changes})`
   - Use `request_changes` if any finding is defective, otherwise `approve`

## Cautions
- Attribute combinations may vary across applications
- Policy rules override default expectations
- Material quality affects inspection outcomes
- Check applicability must be determined before inspection
- Complete all checks even after finding defects

Current observations and environment feedback always override this skill.