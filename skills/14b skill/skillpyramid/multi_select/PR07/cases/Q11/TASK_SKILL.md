# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on settlement_channel, data_access, and other attributes to determine applicable checks and make approval decisions.

## Possible Strategies
1. Identify applicable checks based on public attributes (settlement_channel, data_access, onsite_service, supplier_tier)
2. Execute inspections for each applicable check
3. Compile findings and evidence IDs
4. Make approval decision based on findings

## Retrieved Lessons
- **multi-select-pr07-r05**: settlement_region, data_access, and supplier_tier attributes are key factors in determining check applicability
- **multi-select-pr07-r17**: direct settlement (settlement_channel: direct) requires Check C, while anonymous data access (data_access: anonymous) requires Check E
- **multi-select-pr07-r08**: settlement_channel determines Check C (direct) and Check D (platform) applicability; data_access determines Check E applicability

## Execution Checklist
1. **Check C (Direct settlement documents)**: Inspect if `settlement_channel == "direct"` (current application has direct)
2. **Check E (Data processing terms)**: Inspect if `data_access != "none"` (current application has anonymous)
3. **Check A (Entity identity)**: Tentatively inspect if `settlement_region == "overseas"` (current application has overseas) based on limited evidence
4. **Check B (Account ownership)**: Do not inspect as no clear attribute dependency exists for current supplier_tier: standard
5. **Check D (Platform payment authorization)**: Skip as `settlement_channel == "direct"`
6. **Check F (Onsite staff credentials)**: Skip as `onsite_service == false`

## Cautions
- Do not assume check applicability based on check names alone; strictly follow attribute-based policy
- Check A and B applicability rules are provisional and require further data validation
- Ensure only applicable checks are included in the final report

Current observations and environment feedback always override this skill.