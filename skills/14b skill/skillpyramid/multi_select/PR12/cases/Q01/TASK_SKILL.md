# Supplier Application Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which checks (A-F) are applicable for a supplier application based on public attributes and fixed review policy.

## Possible Strategies
1. Use known rules from historical data to determine applicable checks:
   - Check D applies when settlement_channel is platform
   - Check E applies when data_access is anonymous or personal
   - Check B and F apply when onsite_service is true
   - Check C applies when settlement_channel is direct
   - Check A's applicability is unresolved but may be required

2. Execute inspections for applicable checks using `inspect(application_id, check_id)`

3. Submit report with findings and evidence IDs from inspections

## Retrieved Lessons
- From multi-select-pr12-r01: Check D applies when settlement_channel is platform, Check E applies when data_access is anonymous, Check B and F apply when onsite_service is true
- From multi-select-pr12-r06: Check A and B may be always required regardless of attributes
- From multi-select-pr12-r07: Check E is required when data_access is personal

## Execution Checklist
1. **Inspect Check D** (Platform payment authorization) since settlement_channel is platform
2. **Inspect Check E** (Data processing terms) since data_access is anonymous
3. **Inspect Check B** (Account ownership) and **Check F** (Onsite staff credentials) since onsite_service is true
4. **Skip Check C** (Direct settlement documents) since settlement_channel is platform
5. **Inspect Check A** (Entity identity) as its applicability is unresolved but may be required
6. **Compile findings** from all inspections
7. **Submit report** with:
   - All applicable checks (A, B, D, E, F)
   - Decision: `request_changes` if any finding is defective, otherwise `approve`

## Cautions
- Must not assume check applicability without explicit attribute matching
- Must follow the 12-call budget constraint
- Must use exact check IDs and finding codes from the tool definitions
- Check A's applicability is unresolved and may require further validation
- Always confirm findings before making the final decision

Current observations and environment feedback always override this skill.