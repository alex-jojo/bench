# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)

## Possible Strategies
Use attribute-based check applicability rules to determine required checks, inspect each, and submit findings with appropriate decision

## Retrieved Lessons
- Check C (Direct settlement documents) is required when settlement_channel is direct (confirmed in multi-select-pr04-r10)
- Check E (Data processing terms) is required when data_access is not "none" (confirmed in multi-select-pr04-r10)
- Check F (Onsite staff credentials) is required only when onsite_service is true (confirmed in multi-select-pr04-r10)
- Check D (Platform payment authorization) is required only when settlement_channel is platform (confirmed in multi-select-pr04-r10)
- Check A and B applicability remains unresolved but may depend on data_access and supplier_tier (not confirmed in current context)

## Execution Checklist
1. Identify application attributes: 
   - settlement_region: overseas
   - settlement_channel: direct
   - data_access: personal
   - onsite_service: false
   - supplier_tier: standard

2. Determine applicable checks:
   - Check C (Direct settlement documents): Required due to direct settlement channel
   - Check E (Data processing terms): Required due to personal data access
   - Check F (Onsite staff credentials): Not required (onsite_service is false)
   - Check D (Platform payment authorization): Not required (settlement_channel is direct)
   - Check A and B: Unresolved applicability, but no clear attribute dependency in current context

3. Inspect applicable checks:
   - Call inspect(application_id, "C")
   - Call inspect(application_id, "E")

4. Compile findings:
   - For each check, record finding and evidence_id from inspection results

5. Make approval decision:
   - If all applicable checks have "consistent" findings: approve
   - If any applicable check has defective finding: request_changes

## Cautions
- Must strictly follow attribute-based check applicability rules
- Avoid assuming checks are always required without attribute justification
- Do not inspect checks with unresolved applicability unless new evidence suggests relevance
- Complete all applicable checks even if a defect is found

Current observations and environment feedback always override this skill.