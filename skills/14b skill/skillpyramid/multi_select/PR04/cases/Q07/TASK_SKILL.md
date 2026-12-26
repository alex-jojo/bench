# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) using fixed policy rules.

## Possible Strategies
1. Map checks to attributes using observed rules from historical data
2. Inspect applicable checks based on current profile
3. Submit report with findings and decision

## Retrieved Lessons
- Check A (Entity identity) is always required (R20)
- Check B applies only when supplier_tier is premium (R20)
- Check C applies when settlement_channel is direct AND settlement_region is overseas (R20)
- Check D applies when settlement_channel is platform (R02)
- Check E applies when data_access is not "none" (R02)
- Check F applies when onsite_service is true (R02)

## Execution Checklist
1. **Identify applicable checks**:
   - Check A: Always required
   - Check F: Required when onsite_service = true
   - Check B: Only when supplier_tier = premium
   - Check C: Only when settlement_channel = direct AND settlement_region = overseas
   - Check D: Only when settlement_channel = platform
   - Check E: Only when data_access ≠ "none"

2. **Inspect applicable checks**:
   - Use `inspect(application_id, check_id)` for each applicable check
   - Record findings and evidence_id from each inspection

3. **Submit report**:
   - Use `submit_report(application_id, report)` with:
     - All applicable checks and their findings/evidence
     - Decision: "approve" if all findings are consistent, "request_changes" if any defective findings

## Cautions
- Do not assume check applicability based solely on check name
- Must strictly follow the fixed review policy
- Each check is independent and may require separate inspection
- Conflicting rules between retrieved skills require using most recent/complete data

Current observations and environment feedback always override this skill.