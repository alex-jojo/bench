# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which checks are required for a supplier application by evaluating attribute pairs, following a fixed policy of Boolean functions based on up to two attributes per check.

## Possible Strategies
1. Evaluate the five public attributes: settlement_region (domestic/overseas), settlement_channel (direct/platform), data_access (none/anonymous/personal), onsite_service (true/false), supplier_tier (standard/premium)
2. Select applicable checks based on attribute pairs:
   - Check F (Onsite Staff Credentials) → onsite_service == true
   - Check B (Account Ownership) → supplier_tier == premium or onsite_service == true
   - Check D (Platform Payment Authorization) → settlement_channel == platform
   - Check A (Entity Identity) → settlement_region == overseas
   - Check E (Data Processing Terms) → data_access == personal
3. Execute inspections and generate a final decision

## Retrieved Lessons
- From multi-select-pr02-r08: Check B applies when onsite_service is true
- From multi-select-pr02-r13: Check D applies when settlement_channel is platform
- From supplier-application-check-applicability-framework: Each check depends on at most two attributes

## Execution Checklist
1. **Check F (Onsite Staff Credentials)**: 
   - Inspect with `inspect("P1", "F")`
   - Applicable since `onsite_service: true`

2. **Check B (Account Ownership)**: 
   - Inspect with `inspect("P1", "B")`
   - Applicable since `onsite_service: true` (from R08)

3. **Check D (Platform Payment Authorization)**: 
   - Inspect with `inspect("P1", "D")`
   - Applicable since `settlement_channel: platform`

4. **Check A (Entity Identity)**: 
   - Inspect with `inspect("P1", "A")`
   - Applicable since `settlement_region: overseas`

5. **Check E (Data Processing Terms)**: 
   - Skip since `data_access: anonymous` (not personal)

6. **Submit Report**: 
   - Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - Reserve one call for submission

## Cautions
- Check B may depend on both supplier_tier and onsite_service
- Ensure all applicable checks are inspected even if defects are found
- Data_access: anonymous may affect Check E applicability
- Always verify findings against the full policy and historical records

Current observations and environment feedback always override this skill.