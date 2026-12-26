# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and material evidence.

## Possible Strategies
1. Map checks A-F to profile attributes using observed rules from historical trajectories
2. Execute inspect calls for applicable checks
3. Submit report with findings and decision based on material consistency

## Retrieved Lessons
- **multi-select-pr02-r09**: Check A applies when supplier_tier is premium; Check B applies when settlement_channel=platform AND onsite_service=true; Check D applies when settlement_channel=platform; Check E applies when data_access=personal; Check F applies when onsite_service=true
- **multi-select-pr02-r19**: Confirmed Check D applies for platform settlement channel
- **multi-select-pr02-r06**: Check F applies when onsite_service=true

## Execution Checklist
1. **Identify applicable checks** based on profile:
   - Check A: supplier_tier == "premium" ✅
   - Check B: settlement_channel == "platform" AND onsite_service == true ✅
   - Check D: settlement_channel == "platform" ✅
   - Check E: data_access == "personal" ✅
   - Check F: onsite_service == true ✅
   - Check C: Not applicable (settlement_channel != "direct")

2. **Execute inspect calls** for each applicable check:
   - Call `inspect(application_id, "A")` for Entity Identity
   - Call `inspect(application_id, "B")` for Account Ownership
   - Call `inspect(application_id, "D")` for Platform Payment Authorization
   - Call `inspect(application_id, "E")` for Data Processing Terms
   - Call `inspect(application_id, "F")` for Onsite Staff Credentials

3. **Compile findings** from inspections:
   - Record `finding` and `evidence_id` for each check
   - If any finding is defective (e.g., "subject_identity_mismatch"), mark for request_changes

4. **Submit final report**:
   - Use `submit_report(application_id, report)` with:
     - `checks`: Array of objects with check_id, finding, and evidence_id
     - `decision`: "approve" if all findings are consistent, else "request_changes"

## Cautions
- Do not assume check applicability based solely on check names
- Material defects in inspected checks still require inspection and reporting
- Ensure all applicable checks are inspected even if early defects are found
- Check C is not applicable for this profile (settlement_channel=platform)

Current observations and environment feedback always override this skill.