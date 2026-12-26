# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review using attribute-based check applicability and inspection tools

## Possible Strategies
1. Evaluate each of the six checks (A-F) against the application's five public attributes
2. Use retrieved skill patterns to determine check applicability
3. Execute inspections for applicable checks
4. Submit a report with findings and appropriate decision

## Retrieved Lessons
- Check D (Platform payment authorization) applies when settlement_channel is platform (R13, R19)
- Check E applies when data_access is personal (R13)
- Check F applies when onsite_service is true (R03, R04)
- Check A may apply when supplier_tier is premium (R06, R19)
- Check B may apply when data_access is not none (R06)
- Check C applies when settlement_channel is direct (R03, R19)

## Execution Checklist
1. **Identify public attributes** from application profile:
   - settlement_region: domestic
   - settlement_channel: platform
   - data_access: none
   - onsite_service: false
   - supplier_tier: standard

2. **Determine applicable checks**:
   - **Check D**: settlement_channel is platform → Apply
   - **Check B**: data_access is none → Skip (R06 suggests B applies for non-none)
   - **Check E**: data_access is none → Skip (R13 shows E applies for personal)
   - **Check F**: onsite_service is false → Skip
   - **Check A**: supplier_tier is standard → Skip (R06/R19 suggest A applies for premium)
   - **Check C**: settlement_channel is platform → Skip (R03/R19 show C applies for direct)

3. **Execute inspections**:
   - Call `inspect("P1", "D")` for Check D

4. **Submit report**:
   - Include only applicable check (D) with its finding and evidence
   - If finding is "platform_authorization_invalid", use decision: "request_changes"
   - Otherwise, use decision: "approve"

## Cautions
1. Never assume check applicability based on check name alone
2. Verify each check against the application's specific attributes
3. Follow the 12-call budget constraint strictly
4. Only include checks with confirmed applicability in the report
5. Material validity does not affect applicability rules

Current observations and environment feedback always override this skill.