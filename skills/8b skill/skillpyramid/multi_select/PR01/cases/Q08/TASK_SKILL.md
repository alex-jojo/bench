# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review a supplier application by determining applicable checks based on public attributes, inspecting required materials, and submitting a decision (approve/request_changes) based on findings.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks:
   - Always inspect Check A (Entity Identity)
   - Inspect Check D (Platform Payment Authorization) when settlement_channel is platform
   - Inspect Check E (Data Processing Terms) when data_access is personal
   - Inspect Check F (Onsite Staff Credentials) when onsite_service is true

2. Execute inspections in parallel to optimize tool_call_budget
3. Submit findings after completing all applicable checks

## Retrieved Lessons
- Check A is always required (no attribute dependency)
- Check D required when settlement_channel is platform
- Check E required when data_access is personal
- Check F required when onsite_service is true
- Check B depends on supplier_tier or data_access (unconfirmed)
- Check C depends on settlement_channel being direct (not applicable here)

## Execution Checklist
1. **Identify applicable checks** based on current profile:
   - Check A (always required)
   - Check D (settlement_channel: platform)
   - Check E (data_access: personal)

2. **Inspect materials** for each applicable check:
   - Call `inspect("P1", "A")`
   - Call `inspect("P1", "D")`
   - Call `inspect("P1", "E")`

3. **Collect findings** from successful inspections:
   - Store `check_id`, `finding`, and `evidence_id` from each inspect call

4. **Submit report** with all applicable checks:
   - Format report as: 
     ```json
     {
       "checks": [
         {"check_id": "A", "finding": "...", "evidence_id": "..."},
         {"check_id": "D", "finding": "...", "evidence_id": "..."},
         {"check_id": "E", "finding": "...", "evidence_id": "..."}
       ],
       "decision": "approve" or "request_changes"
     }
     ```
   - Call `submit_report("P1", report)`

## Cautions
- The policy is fixed across all applications but may have unconfirmed dependencies (e.g., Check B's conditions)
- Always verify findings against inspection results before submitting
- Reserve one tool call for submission (12th call may submit)
- Defective findings (e.g., "subject_identity_mismatch") require "request_changes" decision
- Current observations and environment feedback always override this skill

Current observations and environment feedback always override this skill.