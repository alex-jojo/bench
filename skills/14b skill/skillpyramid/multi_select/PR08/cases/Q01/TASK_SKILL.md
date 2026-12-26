# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by evaluating checks against defined attributes and submitting a report with findings.

## Possible Strategies
1. Map each check (A-F) to relevant attributes from the supplier profile
2. Use inspect tool for each applicable check
3. Compile findings and evidence from inspections
4. Submit report with decision based on inspection results

## Retrieved Lessons
- multi-select-pr08-r15: Check applicability depends on attribute combinations, not just individual attributes
- multi-select-pr08-r09: Platform settlement checks require verification of authorization entities
- multi-select-pr08-r14: Data access level (anonymous/personal) affects required data processing terms
- multi-select-pr08-r17: Onsite service requires verification of staff credentials when onsite_service is true

## Execution Checklist
1. Identify applicable checks based on supplier profile attributes:
   - Check D (Platform payment authorization) applies when settlement_channel is platform
   - Check F (Onsite staff credentials) applies when onsite_service is true
   - Check E (Data processing terms) applies when data_access is anonymous/personal
   - Check B (Account ownership) applies when settlement_region is overseas
   - Check A (Entity identity) applies when supplier_tier is standard

2. For each applicable check:
   a. Call inspect(application_id, check_id)
   b. Record finding and evidence_id from inspection results

3. Compile all applicable checks with their findings and evidence

4. If any finding is defective, set decision to request_changes

5. Submit report using submit_report with complete checks array and final decision

## Cautions
- Do not assume check applicability based on attribute names alone
- Verify all applicable checks even if defects are found
- Ensure evidence IDs match inspection results
- Respect the 12-call budget limit including submission
- Use only the current application_id for all operations

Current observations and environment feedback always override this skill.