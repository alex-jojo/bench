# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review with attribute-based check applicability determination and structured reporting

## Possible Strategies
1. Map supplier profile attributes to applicable checks using predefined conditions
2. Execute inspect calls for each applicable check
3. Compile findings and evidence into structured report
4. Make final approval decision based on findings

## Retrieved Lessons
- Check applicability is determined by settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier attributes
- Platform payment authorization (Check D) is required when settlement_channel is platform
- Data processing terms (Check E) is required when data_access is personal
- Onsite staff credentials (Check F) is required when onsite_service is true
- Entity identity (Check A) applies when supplier_tier is standard
- Account ownership (Check B) applies when settlement_region is overseas or data_access is none (not applicable here)

## Execution Checklist
1. Use supplier profile attributes to determine applicable checks:
   - Check A applies when supplier_tier is standard (current profile: standard)
   - Check D applies when settlement_channel is platform (current profile: platform)
   - Check E applies when data_access is personal (current profile: personal)
   - Check F does not apply (onsite_service is false)
   - Check B does not apply (settlement_region is domestic, data_access is personal)
   - Check C does not apply (settlement_channel is platform)

2. For each applicable check (A, D, E):
   - Call inspect(application_id, check_id)
   - Record finding and evidence_id from inspection result

3. Compile findings into report:
   - Include all applicable checks with their findings and evidence
   - Use request_changes if any finding is defective
   - Use approve if all findings are consistent

4. Submit report with submit_report(application_id, report)

## Cautions
- Must not assume check applicability based on check names alone
- Must strictly follow attribute-based conditions for check applicability
- Must complete all applicable checks even if defects are found
- Must use exactly the checks determined to be applicable in the report

Current observations and environment feedback always override this skill.