# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by evaluating attribute-based checks and submitting compliant reports based on policy rules.

## Possible Strategies
1. Identify applicable checks using attribute combinations
2. Inspect each applicable check's material evidence
3. Document findings with evidence IDs
4. Submit a decision based on inspection results

## Retrieved Lessons
- **Check A (Entity Identity)**: Applied when `settlement_region` is `domestic` (observed in current profile)
- **Check B (Account Ownership)**: Applied when `onsite_service == "true"` or `supplier_tier == "standard"` (both conditions met)
- **Check C (Direct Settlement Documents)**: Applied when `settlement_channel == "direct"` (current profile)
- **Check E (Data Processing Terms)**: Applied when `supplier_tier == "standard"` (current profile)
- **Check F (Onsite Staff Credentials)**: Applied when `onsite_service == "true"` (current profile)

## Execution Checklist
1. **Check A**: `inspect("P1", "A")` - Verify entity identity (required for domestic settlements)
2. **Check B**: `inspect("P1", "B")` - Confirm account ownership (required for standard tier)
3. **Check C**: `inspect("P1", "C")` - Validate direct settlement documents (required for direct channel)
4. **Check E**: `inspect("P1", "E")` - Ensure data processing terms (required for standard tier)
5. **Check F**: `inspect("P1", "F")` - Verify onsite staff credentials (required for onsite service)
6. **Submit Report**: After collecting findings, call `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`

## Cautions
- Attribute dependencies may change applicability (e.g., `settlement_region` affects Check A)
- Material defects require continued inspection (e.g., defective documents in Check C)
- Complete all applicable checks even after finding defects
- Reserve one call for final submission

Current observations and environment feedback always override this skill.