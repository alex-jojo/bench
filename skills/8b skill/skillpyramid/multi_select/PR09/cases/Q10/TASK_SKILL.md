# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically evaluate supplier applications by applying attribute-dependent checks and submitting a compliant report based on the organization's fixed policy.

## Possible Strategies
1. Execute mandatory entity verification checks (A and B) first
2. Apply conditional checks based on attribute values:
   - Check C if settlement_channel is direct
   - Check E if data_access is personal
   - Check F if onsite_service is true
3. Aggregate findings from all applicable checks
4. Submit report with findings and decision

## Retrieved Lessons
- Always require entity verification checks (A/B) through the shared skill
- Conditional checks (C-E, D-F) depend on specific attribute combinations
- Must complete mandatory checks before conditional inspections
- No attribute dependencies for core entity verification

## Execution Checklist
1. **Entity Verification**:
   - Inspect Check A: Compare applicant's name with credential
   - Inspect Check B: Compare account owner's entity ID with applicant's
   - *Required for all applications*

2. **Conditional Checks**:
   - Since settlement_channel is direct: Inspect Check C (Direct settlement documents)
   - Since data_access is personal: Inspect Check E (Data processing terms)
   - Since onsite_service is true: Inspect Check F (Onsite staff credentials)
   - *These checks are triggered by specific attribute combinations*

3. **Report Submission**:
   - Compile findings from all applicable checks
   - Use evidence IDs from inspect calls
   - Decide to approve if all findings are consistent, otherwise request changes

## Cautions
- Attribute dependencies may vary across applications
- Ensure checks are evaluated against correct attribute combinations
- Policy may require checks even if material appears consistent
- Complete all applicable checks before submission

Current observations and environment feedback always override this skill.