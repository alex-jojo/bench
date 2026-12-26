# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using attribute-based checks for settlement, data access, and service requirements.

## Possible Strategies
1. Map each check (A-F) to the supplier's profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)
2. Use inspect() for checks that apply based on the profile
3. Submit findings with evidence IDs and determine approval status

## Retrieved Lessons
- multi-select-pr12-r07: Check applicability depends on attributes like settlement_channel (direct) and data_access (none)
- multi-select-pr12-r10: Always include evidence IDs from inspect() in the report
- multi-select-pr12-r18: Prioritize checks that match profile attributes to avoid unnecessary calls

## Execution Checklist
1. Use inspect() for checks that match the supplier's profile:
   - Check C (Direct settlement documents) applies when settlement_channel is direct
   - Check F (Onsite staff credentials) applies when onsite_service is true
   - Check A (Entity identity) applies when supplier_tier is standard (based on R18)
2. Collect findings and evidence IDs from each inspect() call
3. Submit report with all applicable checks and determine:
   - approve if all findings are consistent
   - request_changes if any finding is defective

## Cautions
- Complete all applicable checks even if defects are found
- Never exceed the 12-call budget (reserve final call for submit_report)
- Use exact check IDs (A-F) and evidence IDs from inspect() results in the report
- Do not assume checks are required based on check names alone

Current observations and environment feedback always override this skill.