# Supplier Application Review Policy Implementation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Implement supplier application review policy based on settlement region, channel, data access, onsite service, and supplier tier attributes

## Possible Strategies
1. Use attribute-based check applicability rules from retrieved skills
2. Execute inspections in parallel for all applicable checks
3. Compile findings and make final decision based on consistency

## Retrieved Lessons
- conditional-supplier-check-application: Checks are triggered based on specific attribute combinations (e.g., platform settlement requires check D)
- multi-select-pr08-r18: Premium tier applications require additional verification of platform authorization (check D)
- multi-select-pr08-r20: Personal data access requires validation of data processing terms (check E)
- multi-select-pr08-r05: Overseas settlement region requires verification of direct settlement documents (check C)

## Execution Checklist
1. Identify applicable checks based on:
   - settlement_channel=platform → check D
   - data_access=personal → check E
   - supplier_tier=premium → check A
   - data_access=personal + supplier_tier=premium → check B
2. For each applicable check:
   a. Call inspect(P1, check_id)
   b. Record finding and evidence_id
3. If any finding is defective (e.g., platform_authorization_invalid), request changes
4. Submit report with all applicable checks and decision

## Cautions
- Do not assume check applicability without explicit attribute matching
- Always verify platform authorization (check D) for platform settlement
- Ensure data processing terms (check E) are validated for personal data access
- Complete all applicable checks even if defects are found
- Reserve final call for submit_report

Current observations and environment feedback always override this skill.