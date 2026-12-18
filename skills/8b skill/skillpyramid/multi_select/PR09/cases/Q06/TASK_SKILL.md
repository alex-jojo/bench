# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply review checks to supplier applications based on attribute dependencies, inspect required materials, and generate a report with findings and decision.

## Possible Strategies
1. Inspect mandatory entity checks (A and B) first as they are always required
2. Inspect conditional checks based on attribute values:
   - Check D (Platform Payment Authorization) when settlement_channel is platform
   - Check E (Data Processing Terms) when data_access is personal
   - Check F (Onsite Staff Credentials) when onsite_service is true
3. Aggregate findings from all applicable checks
4. Submit report with findings and decision

## Retrieved Lessons
- Always require entity verification checks (A and B) as per multi-select-pr09-r08
- Platform payment settlements (settlement_channel: platform) trigger Check D inspection
- Data access level (data_access: none/anonymous/personal) determines Check E applicability
- Onsite service status (onsite_service: true/false) determines Check F applicability

## Execution Checklist
1. Inspect Check A (Entity identity) using application_id "P1" and material_handle "M1"
2. Inspect Check B (Account ownership) using application_id "P1" and material_handle "M2"
3. Inspect Check D (Platform payment authorization) using application_id "P1" and material_handle "M4" (since settlement_channel is platform)
4. Verify all findings are consistent:
   - Check A: Compare applicant's name with credential
   - Check B: Compare account owner's entity ID with applicant's
   - Check D: Validate authorizing entity and signature verification
5. Submit report with all applicable checks, evidence IDs, and decision (approve/request_changes)

## Cautions
- Entity checks (A and B) are always required regardless of other attributes
- Platform payment settlements (settlement_channel: platform) require Check D inspection
- Data access level (data_access: none) means Check E is not applicable
- Onsite service status (onsite_service: false) means Check F is not applicable
- Complete all applicable checks before submission

Current observations and environment feedback always override this skill.