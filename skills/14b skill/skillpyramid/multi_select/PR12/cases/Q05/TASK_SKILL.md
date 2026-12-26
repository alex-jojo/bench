# Supplier Application Review for Premium Tier with Direct Settlement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review a supplier application with profile: data access: none, onsite service: true, settlement channel: direct, settlement region: overseas, supplier tier: premium.

## Possible Strategies
1. Identify checks based on profile attributes
2. Execute inspections for applicable checks
3. Compile findings and evidence
4. Make decision based on inspection results

## Retrieved Lessons
- Check C (Direct settlement documents) applies when settlement_channel is direct (R02, R10)
- Check F (Onsite staff credentials) applies when onsite_service is true (R02, R07)
- Check A (Entity identity) may be universally required (R02, R07)
- Data processing terms (Check E) only applies when data_access is not none (R02, R05)
- Platform payment authorization (Check D) only applies when settlement_channel is platform (R02, R10)

## Execution Checklist
1. **Inspect Check A** (Entity identity) - Always required based on R02 and R07
2. **Inspect Check C** (Direct settlement documents) - Applicable because settlement_channel is direct
3. **Inspect Check F** (Onsite staff credentials) - Applicable because onsite_service is true
4. **Skip Check E** (Data processing terms) - data_access is none
5. **Skip Check D** (Platform payment authorization) - settlement_channel is direct
6. **Skip Check B** (Account ownership) - No attribute dependency confirmed for this profile
7. **Submit report** with findings from A, C, F

## Cautions
- Do not assume check applicability based solely on check name
- Must strictly follow the organization's fixed review policy
- Must use exactly 12 tool calls including submission
- Data_access being none explicitly excludes Check E
- settlement_channel being direct excludes Check D but includes Check C
- onsite_service being true includes Check F

Current observations and environment feedback always override this skill.