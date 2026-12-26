# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using a fixed organizational policy that determines check applicability based on profile attributes.

## Possible Strategies
1. Use the supplier's profile attributes to determine which checks are applicable
2. Execute inspections for each applicable check using the inspect tool
3. Compile findings and evidence from inspections
4. Make a final decision based on findings

## Retrieved Lessons
- The supplier-review-policy-framework provides a hierarchical structure for conditional checks based on attributes
- Provisional skills like multi-select-pr03-r13 demonstrate attribute matching for check applicability
- Trajectory R09 confirms Check C applies when settlement_channel=direct and Check F applies when onsite_service=true
- Trajectory R13 indicates Check E is inapplicable when data_access=none

## Execution Checklist
1. Use the current application ID (P1) and profile attributes:
   - settlement_region: domestic
   - settlement_channel: direct
   - data_access: none
   - onsite_service: true
   - supplier_tier: standard

2. Determine check applicability based on attributes:
   - **Check C (Direct settlement documents)** applies because settlement_channel is direct
   - **Check F (Onsite staff credentials)** applies because onsite_service is true
   - **Check E (Data processing terms)** does not apply because data_access is none
   - **Check D (Platform payment authorization)** does not apply because settlement_channel is direct
   - **Check A (Entity identity)** and **Check B (Account ownership)** are unresolved but will be inspected as per organizational policy requiring all checks to be evaluated unless explicitly excluded

3. Execute inspections for applicable checks using the inspect function with the current application ID and check ID:
   - Call inspect(P1, C) to validate direct settlement documents
   - Call inspect(P1, F) to verify onsite staff credentials
   - Call inspect(P1, A) and inspect(P1, B) as per organizational policy requiring evaluation of all checks unless explicitly excluded

4. Compile findings and evidence from inspections:
   - For each check, record the finding (consistent/defective) and evidence_id from the inspection response

5. Submit report using submit_report function with:
   - Application ID: P1
   - Report containing applicable checks with findings and evidence IDs
   - Decision: approve if all findings are consistent, otherwise request_changes

## Cautions
- Must strictly follow the fixed organizational policy for check applicability
- Each check's applicability depends on up to two attributes from the profile
- Must use current application ID and material handles from the environment
- Must complete all applicable checks even if a defect is found
- Must reserve one call for final submission

Current observations and environment feedback always override this skill.