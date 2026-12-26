# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by evaluating checks (A-F) based on profile attributes and submitting a report.

## Possible Strategies
1. Identify applicable checks based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)
2. Execute inspect calls for each applicable check
3. Compile findings and evidence from inspections
4. Make final decision based on inspection results

## Retrieved Lessons
- Supplier checks (A-F) are Boolean functions of up to two attributes from the profile
- Direct settlement documents (Check C) apply when settlement_channel is direct
- Onsite staff credentials (Check F) apply when onsite_service is true
- Data processing terms (Check E) are not required when data_access is none
- Entity identity (Check A) applies when supplier_tier is premium

## Execution Checklist
1. **Identify applicable checks** based on profile attributes:
   - **Check A** (Entity identity): Applicable if `supplier_tier == "premium"` (current profile: premium)
   - **Check B** (Account ownership): Not applicable if `data_access == "none"` (current profile: none)
   - **Check C** (Direct settlement documents): Applicable if `settlement_channel == "direct"` (current profile: direct)
   - **Check D** (Platform payment authorization): Not applicable if `settlement_channel != "platform"` (current profile: direct)
   - **Check E** (Data processing terms): Not applicable if `data_access == "none"` (current profile: none)
   - **Check F** (Onsite staff credentials): Applicable if `onsite_service == true` (current profile: true)

2. **For each applicable check** (A, C, F):
   - Call `inspect(application_id, check_id)`
   - Record `finding` and `evidence_id` from inspection result

3. **Compile findings**:
   - If any finding is defective (e.g., `subject_identity_mismatch`, `direct_settlement_material_invalid`, `onsite_qualification_invalid`), set decision to `request_changes`
   - If all findings are `consistent`, set decision to `approve`

4. **Submit report** with:
   - All applicable checks (A, C, F) and their findings/evidence
   - Decision: `approve` or `request_changes`

## Cautions
- Never assume check applicability based on check name alone
- Must use only the current application's attributes and inspection results
- Must complete all applicable checks even if defects are found
- Must reserve one call for final submission

Current observations and environment feedback always override this skill.