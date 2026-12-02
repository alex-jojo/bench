# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional checks to supplier applications based on attribute combinations, starting with mandatory entity identity verification. Determine applicability using the organization's fixed review policy and submit a comprehensive report.

## Possible Strategies
1. Always perform entity identity verification (Check A) as a prerequisite
2. Apply conditional checks based on attribute values:
   - Check C (Direct settlement documents) if settlement_channel is direct
   - Check D (Platform payment authorization) if settlement_region is overseas
   - Check E (Data processing terms) if data_access is personal
3. Inspect all applicable checks in parallel
4. Submit report with findings and evidence IDs

## Retrieved Lessons
- From multi-select-pr04-r09: Check D applies to overseas settlements, Check C applies to direct channels
- From multi-select-pr04-r12: Check E applies to personal data access
- From multi-select-pr04-r20: Check A is always required as a mandatory prerequisite

## Execution Checklist
1. Inspect Check A (Entity identity) - Always required
2. Inspect Check C (Direct settlement documents) - Applicable due to direct settlement channel
3. Inspect Check D (Platform payment authorization) - Applicable due to overseas settlement region
4. Inspect Check E (Data processing terms) - Applicable due to personal data access
5. Collect findings and evidence IDs from all applicable checks
6. Submit report with:
   - All applicable checks (A, C, D, E)
   - Findings from inspections
   - Evidence IDs from successful inspections
   - Decision: approve if no defective findings, request_changes otherwise

## Cautions
- Check B (Account ownership) may require additional attributes not fully tested in current examples
- Check F (Onsite staff credentials) is not applicable due to false onsite_service value
- Defective findings in any applicable check require request_changes
- Ensure all mandatory checks (A) are completed before conditional checks
- Verify attribute-based applicability for each check (C, D, E) against current application profile

Current observations and environment feedback always override this skill.