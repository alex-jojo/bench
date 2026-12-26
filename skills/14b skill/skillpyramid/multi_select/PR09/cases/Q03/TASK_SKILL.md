# Supplier Application Review (Attribute-Based)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using attribute-based check applicability for settlement, data access, and service parameters.

## Possible Strategies
1. Map attributes to checks using the organization's fixed policy
2. Execute inspections for each applicable check
3. Compile findings and evidence
4. Decide approval based on consistency of findings

## Retrieved Lessons
- Use attribute mappings to determine check applicability (supplier-application-review-abstract)
- For data_access=personal, check E (data processing terms) is required (multi-select-pr09-r02)
- For onsite_service=true, check F (onsite staff credentials) is required (multi-select-pr09-r17)
- For settlement_channel=platform, check D (platform payment authorization) is required (multi-select-pr09-r02)
- For supplier_tier=premium and data_access=personal, check B (account ownership) is required (multi-select-pr09-r02)
- For supplier_tier=premium, check A (entity identity) may be required based on trajectory R02 (multi-select-pr09-r02)

## Execution Checklist
1. Identify applicable checks based on:
   - data_access=personal → check E
   - onsite_service=true → check F
   - settlement_channel=platform → check D
   - data_access=personal AND supplier_tier=premium → check B
   - supplier_tier=premium → check A (tentative based on trajectory R02)
2. For each applicable check:
   - Call inspect(application_id, check_id)
   - Record finding and evidence_id
3. If any finding is defective (e.g., data_terms_missing, onsite_qualification_invalid), use request_changes
4. Submit report with all applicable checks and decision

## Cautions
- Never assume check requirements from check names alone
- Complete all applicable checks even if defects are found
- Respect the 12-call budget limit (1 call for submit_report)
- Use evidence_ids from current episode only
- Check A applicability for premium tiers is provisional and requires validation

Current observations and environment feedback always override this skill.