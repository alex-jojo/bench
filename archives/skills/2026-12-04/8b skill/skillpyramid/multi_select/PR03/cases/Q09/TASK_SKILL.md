# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, and submitting compliant reports with appropriate decisions.

## Possible Strategies
1. Evaluate check applicability using attribute combinations
2. Inspect all applicable checks to gather evidence
3. Compile findings into a compliant submission report
4. Use `request_changes` if any findings are defective, otherwise `approve`

## Retrieved Lessons
- **Check A (Entity identity)**: Always applicable (no attribute dependency)
- **Check B (Account ownership)**: Required if `supplier_tier = "standard"`
- **Check D (Platform payment authorization)**: Required if `settlement_channel = "platform"`
- **Check E (Data processing terms)**: Required if `data_access = "personal"`
- **Check F (Onsite staff credentials)**: Required if `onsite_service = true` (not applicable here)
- **Check C (Direct settlement documents)**: Required if `settlement_channel = "direct"` (not applicable here)

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check A: Always applicable
   - Check B: `supplier_tier = "standard"` → applicable
   - Check D: `settlement_channel = "platform"` → applicable
   - Check E: `data_access = "personal"` → applicable
   - Check F: `onsite_service = false` → not applicable

2. **Inspect Applicable Checks**:
   - `inspect("P1", "A")` → Verify entity identity
   - `inspect("P1", "B")` → Verify account ownership
   - `inspect("P1", "D")` → Verify platform authorization
   - `inspect("P1", "E")` → Verify data processing terms

3. **Submit Report**:
   - Include findings and evidence IDs for all applicable checks
   - Use `request_changes` if any findings are defective (e.g., `account_owner_mismatch`)
   - Complete all applicable checks even if defects are found

## Cautions
- **Unresolved Conditions**: Check C and F may require additional inspections if attributes change
- **Defective Materials**: Defective findings (e.g., `data_terms_missing`) trigger `request_changes` but do not affect applicability
- **Attribute Dependencies**: Some checks depend on specific attribute combinations (e.g., `supplier_tier` for Check B)
- **Submission Constraints**: Must include all applicable checks in the report

Current observations and environment feedback always override this skill.