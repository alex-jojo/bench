# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)

## Possible Strategies
1. Identify checks based on profile attributes using established rules
2. Inspect each applicable check using the `inspect` tool
3. Compile findings and evidence IDs from inspections
4. Submit report with approve or request_changes decision

## Retrieved Lessons
- Check C (Direct settlement documents) is required when settlement_channel is direct
- Check E (Data processing terms) is required when data_access is not "none"
- Check F (Onsite staff credentials) is required when onsite_service is true
- Check A and B may be always required based on some trajectories but require further validation

## Execution Checklist
1. **Check C**: Inspect if settlement_channel is "direct"
2. **Check E**: Inspect if data_access is "anonymous" or "personal"
3. **Check F**: Inspect if onsite_service is true
4. **Check A and B**: Inspect based on retrieved skills suggesting they may be always required
5. **Check D**: Skip if settlement_channel is "direct"

## Cautions
- Do not assume check applicability based on check names alone
- Ensure all applicable checks are inspected even if material defects are found
- Use the fixed policy to determine check applicability, not intuitive expectations

Current observations and environment feedback always override this skill.