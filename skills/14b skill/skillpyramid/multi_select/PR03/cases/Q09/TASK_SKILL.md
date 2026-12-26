# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on fixed policy rules and public attributes.

## Possible Strategies
1. Identify applicable checks based on public attributes
2. Execute inspections in parallel where possible
3. Compile findings and evidence IDs
4. Submit report with appropriate decision

## Retrieved Lessons
- Check E (Data processing terms) is required when data_access is personal (from multi-select-pr03-r19)
- Check D (Platform payment authorization) applies when settlement_channel is platform (from multi-select-pr03-r17)
- Check F is not required when onsite_service is false (from multi-select-pr03-r19)
- Check C is not required for domestic settlements (from multi-select-pr03-r03)

## Execution Checklist
1. **Inspect Check D** (Platform payment authorization) since settlement_channel is platform
2. **Inspect Check E** (Data processing terms) since data_access is personal
3. **Inspect Check A** (Entity identity) and **Check B** (Account ownership) as they were applied in previous examples
4. **Skip Check C** (Direct settlement documents) since settlement_region is domestic
5. **Skip Check F** (Onsite staff credentials) since onsite_service is false
6. Collect findings and evidence IDs from inspections
7. Submit report with:
   - All applicable checks (A, B, D, E)
   - Decision: approve if all findings are consistent, else request_changes

## Cautions
- Do not assume check applicability based solely on check names
- Must strictly follow the organization's fixed policy for check evaluation
- Ensure all applicable checks are inspected even if defects are found
- Budget constraint: 12 calls available, reserve one for submission

Current observations and environment feedback always override this skill.