# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by identifying applicable checks based on attribute combinations, inspecting required checks, compiling findings, and submitting a report with a decision.

## Possible Strategies
1. Determine applicable checks using attribute combinations
2. Inspect required checks using the inspect tool
3. Compile findings with evidence IDs
4. Submit report with decision (approve/request_changes)

## Retrieved Lessons
- **multi-select-pr10-r13**: Direct settlement document verification with region/channel/tier correlation
- **multi-select-pr10-r19**: Premium tier specific checks with data access considerations
- **multi-select-pr10-r09**: Attribute-based check applicability determination

## Execution Checklist
1. **Check Applicability**:
   - **Check A (Entity Identity)**: Required when `data_access == "anonymous"` (current profile matches)
   - **Check C (Direct Settlement Documents)**: Required when `settlement_channel == "direct"` (current profile matches)
   - **Check B (Account Ownership)**: Not applicable (tier is premium, onsite_service is false)
   - **Check E (Data Processing Terms)**: Not applicable (data_access is anonymous, tier is premium)
   - **Check F (Onsite Staff Credentials)**: Not applicable (onsite_service is false)

2. **Inspect Required Checks**:
   - Call `inspect("P1", "A")` to verify entity identity
   - Call `inspect("P1", "C")` to validate direct settlement documents

3. **Submit Report**:
   - Include findings and evidence IDs from inspections
   - Use `request_changes` if any applicable check has a defective finding
   - Otherwise, approve the application

## Cautions
- Policy requires checking up to two attributes per check
- Premium tier may require additional verification
- Direct settlement needs document validation
- Anonymous data access requires specific terms checks
- Reserve one call for submission

Current observations and environment feedback always override this skill.