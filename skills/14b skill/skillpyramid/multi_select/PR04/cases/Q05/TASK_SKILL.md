# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and material evidence.

## Possible Strategies
1. Use attribute-based rules from retrieved skills to determine applicable checks
2. Inspect each applicable check using the inspect tool
3. Compile findings and evidence IDs from inspections
4. Submit report with findings and decision to approve or request changes

## Retrieved Lessons
- Check C (Direct settlement documents) applies when settlement_channel=direct AND settlement_region=overseas
- Check F (Onsite staff credentials) applies when onsite_service=true
- Check B (Account ownership) may apply when supplier_tier=premium
- Check A (Entity identity) may be always required
- Check E (Data processing terms) applies when data_access≠none
- Check D (Platform payment authorization) applies when settlement_channel=platform

## Execution Checklist
1. **Identify applicable checks** based on profile attributes:
   - Check A: Always required (tentative)
   - Check B: If supplier_tier=premium
   - Check C: If settlement_channel=direct AND settlement_region=overseas
   - Check D: If settlement_channel=platform
   - Check E: If data_access=anonymous OR personal
   - Check F: If onsite_service=true

2. **Inspect each applicable check** using `inspect(application_id, check_id)`

3. **Compile findings**:
   - For each check, record finding and evidence_id from inspection results
   - Use findings to determine if any are defective (e.g., data_terms_missing, onsite_qualification_invalid)

4. **Submit report**:
   - Include all applicable checks with their findings and evidence_ids
   - Set decision to `approve` if all findings are consistent, otherwise `request_changes`

## Cautions
- Do not assume checks are required based solely on matching attribute names
- Always use the inspect tool to determine findings and evidence IDs
- Complete all applicable checks even if a defect is found
- Use the submit_report tool only after all applicable checks are inspected

Current observations and environment feedback always override this skill.