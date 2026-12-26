# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review for PR01_multi_v1 environment, determining applicable checks and submission decisions based on public attributes.

## Possible Strategies
1. Identify applicable checks using attribute-based rules from historical data
2. Execute inspections for each applicable check
3. Compile findings and evidence IDs from inspections
4. Submit final report with decision to approve or request changes

## Retrieved Lessons
- From multi-select-pr05-r19: Checks C, E, and F have clear attribute dependencies (direct settlement channel, personal data access, onsite service)
- From multi-select-pr05-r15: Premium tier may trigger additional checks
- From multi-select-pr05-r03: Platform settlement channel triggers Check D, personal data access triggers Check E

## Execution Checklist
1. **Identify attributes**:
   - settlement_channel: platform
   - data_access: personal
   - supplier_tier: premium
   - onsite_service: false
   - settlement_region: overseas

2. **Select applicable checks**:
   - **Check A**: Entity identity (always required based on partial evidence)
   - **Check B**: Account ownership (premium tier + personal data access)
   - **Check D**: Platform payment authorization (settlement_channel = platform)
   - **Check E**: Data processing terms (data_access = personal)

3. **Execute inspections**:
   - Call `inspect(application_id, "A")`
   - Call `inspect(application_id, "B")`
   - Call `inspect(application_id, "D")`
   - Call `inspect(application_id, "E")`

4. **Compile findings**:
   - Use returned `finding` and `evidence_id` from each inspection
   - If any finding is defective (e.g., "platform_authorization_invalid"), set decision to `request_changes`

5. **Submit report**:
   - Call `submit_report(application_id, {checks: [...], decision: "approve" or "request_changes"})`

## Cautions
- Check A's applicability is unresolved but included based on partial evidence
- Check B's dependency on premium tier and personal data access is unverified but inferred
- Ensure all applicable checks are inspected even if defects are found
- Never assume check applicability based solely on check name

Current observations and environment feedback always override this skill.