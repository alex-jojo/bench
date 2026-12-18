# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application by determining applicable checks based on the five public attributes and submit a report with findings and decision.

## Possible Strategies
1. Identify applicable checks using attribute combinations:
   - Check C (Direct settlement documents) if `settlement_channel == "direct"`
   - Check E (Data processing terms) if `data_access == "personal"`
   - Check F (Onsite staff credentials) if `onsite_service == true`
2. Inspect applicable checks in any order using `inspect(application_id, check_id)`
3. Submit a report with findings and decision after completing all applicable checks

## Retrieved Lessons
- **Check C**: Applicable when `settlement_channel == "direct"` (confirmed in R08 and R18)
- **Check E**: Applicable when `data_access == "personal"` (confirmed in R10, R15, R18)
- **Check F**: Applicable when `onsite_service == true` (confirmed in R10, R15)
- **Checks A/B**: Applicability depends on entity ID/name matches (material data), but no clear public attribute rules

## Execution Checklist
1. **Inspect Check C** (Direct settlement documents):
   - Call: `inspect("P1", "C")`
   - Verify document number, issuer verification, and validity on application date
2. **Inspect Check E** (Data processing terms):
   - Call: `inspect("P1", "E")`
   - Confirm presence of purpose limitations, access controls, and deletion terms
3. **Inspect Check F** (Onsite staff credentials):
   - Call: `inspect("P1", "F")`
   - Verify staff member's employer and credential validity
4. **Submit Report**:
   - Call: `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - Include findings and evidence IDs from inspections
   - Use `request_changes` if any check has a defective finding

## Cautions
- Material defects in checks (e.g., invalid credentials) require `request_changes`
- Ensure all applicable checks are inspected before submission
- Attribute combinations may trigger multiple checks (e.g., `data_access == "personal"` triggers Check E)
- Entity ID/name checks (A/B) depend on material data not directly tied to public attributes

Current observations and environment feedback always override this skill.