# Supplier Check Application Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply supplier review checks conditionally based on public attributes (settlement_channel, data_access, onsite_service) with attribute-specific triggers for checks (C/D for settlement_channel, E for data_access, F for onsite_service) and unresolved cases for checks A/B requiring further validation

## Possible Strategies
1. Evaluate settlement_channel: apply check C if "direct", check D if "platform"
2. Evaluate data_access: apply check E if "personal" or "anonymous"
3. Evaluate onsite_service: apply check F if true
4. Handle unresolved checks A/B by inspecting them regardless of attributes (tentative assumption)
5. Submit report with findings for all applicable checks

## Retrieved Lessons
- From multi-select-pr08-r10: Check C applies when settlement_channel is direct, Check F applies when onsite_service is true
- From multi-select-pr08-r19: Check C applies when settlement_channel is direct, Check F applies when onsite_service is true
- From multi-select-pr08-r18: Check C applies when settlement_channel is direct, Check F applies when onsite_service is true

## Execution Checklist
1. Identify attributes: settlement_channel (direct), data_access (none), onsite_service (true)
2. Apply checks based on attributes:
   - Check C (Direct settlement documents) - applicable due to settlement_channel: direct
   - Check F (Onsite staff credentials) - applicable due to onsite_service: true
3. Inspect checks C and F using inspect(application_id, check_id)
4. Collect findings and evidence IDs from inspections
5. Submit report with:
   - All applicable checks (C and F)
   - Findings and evidence IDs from inspections
   - Decision: approve if all findings are consistent, request_changes if any finding is defective

## Cautions
- Check A and B applicability is unresolved and may require further validation
- Always maintain separate records for unresolved checks A/B
- No check should be applied without proper attribute verification
- Always use the returned finding and evidence_id strings for that check in the report

Current observations and environment feedback always override this skill.