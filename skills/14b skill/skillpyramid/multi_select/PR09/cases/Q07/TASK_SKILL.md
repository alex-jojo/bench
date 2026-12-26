# Supplier Application Review Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review with attribute-based check applicability determination

## Possible Strategies
1. Map each check (A-F) to its relevant attributes using the organization's fixed policy
2. Evaluate check applicability based on the current application's attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)
3. Execute inspections for applicable checks using the inspect function
4. Compile findings and make approval decision using submit_report

## Retrieved Lessons
- supplier-application-review-abstract: Establishes that each check is a Boolean function of up to two attributes
- multi-select-pr09-r02: Demonstrates handling of direct settlement (C check) and data access (E check) attributes
- multi-select-pr09-r12: Shows how to process onsite_service (F check) and supplier_tier attributes

## Execution Checklist
1. Evaluate check applicability:
   - Check C (Direct settlement documents) applies when settlement_channel is direct and settlement_region is domestic
   - Check F (Onsite staff credentials) applies when onsite_service is true
   - Other checks (A, B, D, E) are not applicable based on current attributes (data_access = none, supplier_tier = standard)

2. Execute inspections:
   - Use inspect function with application_id "P1" and check_id "C"
   - Use inspect function with application_id "P1" and check_id "F"

3. Compile report:
   - Include findings and evidence_id from inspections
   - Use "approve" decision if all findings are consistent
   - Use "request_changes" if any finding is defective

4. Submit report using submit_report function

## Cautions
- Never assume check applicability based on check name alone
- Must strictly follow the organization's fixed policy for check evaluation
- Ensure all applicable checks are inspected even if defects are found
- Current observations and environment feedback always override this skill