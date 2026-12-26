# Supplier Application Review Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by evaluating checks based on settlement region, channel, data access, tier, and onsite_service attributes.

## Possible Strategies
1. Use inspect tool for checks that match supplier attributes
2. Evaluate each check based on policy rules (up to two attributes per check)
3. Collect findings and evidence for applicable checks
4. Submit report with approve or request_changes decision

## Retrieved Lessons
- Attribute-based check applicability requires explicit policy evaluation (supplier-application-review-abstract)
- Direct settlement checks (C) apply when settlement_channel is direct (multi-select-pr09-r19)
- Data processing checks (E) apply when data_access is personal (multi-select-pr09-r17)

## Execution Checklist
1. For each check (A-F), determine if it applies based on:
   - settlement_region (domestic/overseas)
   - settlement_channel (direct/platform)
   - data_access (none/anonymous/personal)
   - supplier_tier (standard/premium)
   - onsite_service (true/false)
2. Use inspect(application_id, check_id) for applicable checks
3. Collect findings and evidence_id from inspection results
4. If any applicable check has finding != "consistent", set decision to request_changes
5. Submit report with all applicable checks and final decision

## Cautions
- Never assume check applicability based on check name (e.g., "platform" check doesn't apply to direct settlement)
- Always verify check conditions using policy rules, not just attribute values
- Complete all applicable checks even if defects are found
- Use only the inspect and submit_report functions from the current action space

Current observations and environment feedback always override this skill.