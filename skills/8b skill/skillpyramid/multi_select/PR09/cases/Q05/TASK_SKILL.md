# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply supplier review checks using attribute-based applicability rules and atomic validation for entity identity and onsite credentials, while maintaining distinct workflows for other checks.

## Possible Strategies
1. Determine applicable checks based on (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)
2. Inspect all applicable checks using the inspect tool
3. Compile findings and submit a report with decision

## Retrieved Lessons
- Use atomic checks for entity identity (Check A) and onsite credentials (Check F)
- Apply checks based on attribute combinations:
  - Check B: Always required
  - Check C: Required if settlement_channel == direct
  - Check D: Required if settlement_region == overseas
  - Check E: Required if data_access == personal
  - Check F: Required if onsite_service == true

## Execution Checklist
1. **Check A (Entity Identity)**: Always required - Compare applicant's name with credential
2. **Check B (Account Ownership)**: Always required - Verify entity ID match
3. **Check C (Direct Settlement Documents)**: Required (settlement_channel == direct) - Validate document number, issuer, and validity
4. **Check D (Platform Payment Authorization)**: Required (settlement_region == overseas) - Verify authorizing entity and signature
5. **Check F (Onsite Staff Credentials)**: Required (onsite_service == true) - Confirm staff employer and credential validity
6. **Submit Report**: Include all applicable checks with findings and evidence IDs. Use request_changes if any check has a defective finding.

## Cautions
- Always inspect Check A and F even if other checks fail
- Check D applicability depends on settlement_region being overseas
- Ensure all checks are completed before submitting the report
- Budget constraints limit the number of inspections

Current observations and environment feedback always override this skill.