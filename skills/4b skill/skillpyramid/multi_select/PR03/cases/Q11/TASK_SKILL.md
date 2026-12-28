# Supplier Application Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier application against fixed review policy to identify applicable checks (A–F) based on public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. Inspect checks dependent on settlement_region and settlement_channel
2. Inspect checks dependent on data_access and supplier_tier
3. Inspect checks dependent on onsite_service and supplier_tier
4. Submit findings for all applicable checks

## Retrieved Lessons
- Check A (Entity Identity) applies when supplier_tier is standard (multi-select-pr03-r02)
- Check B (Account Ownership) applies when supplier_tier is standard (multi-select-pr03-r02)
- Check C (Direct Settlement Documents) applies when settlement_channel is direct and data_access is not none (multi-select-pr03-r07)
- Check E (Data Processing Terms) applies when data_access is anonymous (multi-select-pr03-r08)
- Check F (Onsite Staff Credentials) applies when onsite_service is true (multi-select-pr03-r07)

## Execution Checklist
1. **Check A**: Inspect entity identity (always required for standard tier)
2. **Check B**: Inspect account ownership (always required for standard tier)
3. **Check C**: Inspect direct settlement documents (settlement_channel=direct, data_access=anonymous)
4. **Check E**: Inspect data processing terms (data_access=anonymous)

## Cautions
- Do not assume attribute combinations; verify policy conditions explicitly
- Uninspected checks (e.g., Check D) are not labeled
- Complete all applicable checks even if a defect is found
- Use `request_changes` if any check reveals a defect (e.g., mismatched entity IDs)
- Submit report with findings and evidence IDs for all applicable checks

Current observations and environment feedback always override this skill.