# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the profile attributes: data access: none, onsite service: true, settlement channel: direct, settlement region: overseas, supplier tier: premium.

## Possible Strategies
Evaluate each check against the five attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) to determine applicability. Use the retrieved skills to guide which checks are required.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required. (Skill: multi-select-pr04-r15, multi-select-pr04-r17)
- **Check B (Account Ownership)**: Always required. (Skill: multi-select-pr04-r15, multi-select-pr04-r17)
- **Check C (Direct Settlement Documents)**: Required when settlement_channel is "direct". (Skill: multi-select-pr04-r15, multi-select-pr04-r17)
- **Check D (Platform Payment Authorization)**: Not applicable (settlement_channel is "direct", not "platform"). (Skill: multi-select-pr04-r10, multi-select-pr04-r17)
- **Check E (Data Processing Terms)**: Not applicable (data_access is "none", not "anonymous" or "personal"). (Skill: multi-select-pr04-r10, multi-select-pr04-r17)
- **Check F (Onsite Staff Credentials)**: Required when onsite_service is "true". (Skill: multi-select-pr04-r15, multi-select-pr04-r17)

## Execution Checklist
1. **Inspect Check A**: Verify entity identity (applicant name vs. credential).  
2. **Inspect Check B**: Verify account ownership (entity ID consistency).  
3. **Inspect Check C**: Validate direct settlement documents (document number, issuer verification, validity).  
4. **Inspect Check F**: Confirm onsite staff credentials (employer match, credential validity).  

**Do not inspect Check D or E** as they are not applicable based on the current attributes.

## Cautions
- Only include applicable checks in the report.  
- If any check finds a defect (e.g., mismatch in entity ID), use `request_changes`.  
- Ensure all checks are inspected even if a defect is found.  
- Use the provided `submit_report` function to finalize the review.