# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on settlement, data access, and service attributes

## Possible Strategies
1. Identify applicable checks using the fixed review policy
2. Inspect checks in any order using the inspect function
3. Compile findings and submit report with approve/request_changes decision

## Retrieved Lessons
- multi-select-pr10-r02: Check applicability depends on settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier attributes
- multi-select-pr10-r16: Must inspect all applicable checks even if material defects are found
- multi-select-pr10-r07: Direct settlement checks (C) are required when settlement_channel is direct

## Execution Checklist
1. Determine applicable checks based on:
   - Check C (Direct settlement documents) when settlement_channel is direct
   - Check F (Onsite staff credentials) when onsite_service is true
   - Check B (Account ownership) when data_access is none and supplier_tier is standard
2. For each applicable check:
   - Call inspect(application_id, check_id)
   - Record finding and evidence_id from inspection
3. After inspecting all applicable checks:
   - If any finding is defective, use request_changes
   - Otherwise, use approve
4. Submit report with all applicable checks and decision

## Cautions
- Never assume check applicability based on check name
- Always follow the fixed review policy conditions
- Ensure all applicable checks are inspected even with defects
- Use exactly the check_ids A-F as defined in the task

Current observations and environment feedback always override this skill.