# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review using attribute-based check selection and inspection.

## Possible Strategies
1. Identify public attributes from application profile
2. Apply attribute-based check applicability rules from retrieved skills
3. Inspect applicable checks using inspect() function
4. Compile findings and submit report with decision

## Retrieved Lessons
- Check D (Platform payment authorization) applies when settlement_channel is platform (R13, R19)
- Check F (Onsite staff credentials) applies when onsite_service is true (R06, R04)
- Check E applies when data_access is personal (R13)
- Check B may apply when data_access ≠ none (R06)
- Check A may apply when supplier_tier is premium (R19)
- Check C applies when settlement_channel is direct (R19)

## Execution Checklist
1. Identify application attributes:
   - settlement_region: domestic
   - settlement_channel: platform
   - data_access: none
   - onsite_service: true
   - supplier_tier: standard

2. Select applicable checks:
   - Check D (platform_channel → platform)
   - Check F (onsite_service → true)

3. Execute inspections:
   - Call inspect("P1", "D") for platform payment authorization
   - Call inspect("P1", "F") for onsite staff credentials

4. Compile report:
   - Include findings from checks D and F
   - Use evidence IDs from inspection results
   - If any finding is defective, set decision to request_changes
   - Otherwise, set decision to approve

## Cautions
- Do not assume checks apply based on check names alone
- Verify check applicability strictly through attribute conditions
- Always use current application data, not prior trajectories
- Only include checks with confirmed applicability in report
- Reserve final call for submit_report() with complete findings

Current observations and environment feedback always override this skill.