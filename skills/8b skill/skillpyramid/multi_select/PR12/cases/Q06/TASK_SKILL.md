# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically evaluate supplier applications by identifying applicable checks based on attribute combinations, inspect material evidence, detect inconsistencies, and submit findings with appropriate decision.

## Possible Strategies
1. Determine applicable checks using attribute combinations from the current application profile.
2. Inspect each applicable check's material evidence using the inspect tool.
3. Detect defective findings in inspection results.
4. Submit a comprehensive report with all applicable checks and decision.

## Retrieved Lessons
- **Check D (Platform payment authorization)** applies when `settlement_channel == "platform"` (observed in R08 and R18).
- **Check A (Entity identity)** applies when `supplier_tier == "standard"` or `onsite_service == false` (observed in R08).
- **Check B (Account ownership)** applies when `data_access == "none"` or `settlement_region == "domestic"` (observed in R08).
- **Check E (Data processing terms)** requires `data_access == "personal"` (from R07), which is not met here.
- **Check C (Direct settlement documents)** requires `settlement_channel == "direct"` (from R08), which is not met.
- **Check F (Onsite staff credentials)** requires `onsite_service == true` (from R15), which is not met.

## Execution Checklist
1. **Inspect Check D** (Platform payment authorization) first since `settlement_channel == "platform"`:
   - Call: `inspect("P1", "D")`
   - Verify authorizing entity and signature verification record.

2. **Inspect Check A** (Entity identity) since `supplier_tier == "standard"` and `onsite_service == false`:
   - Call: `inspect("P1", "A")`
   - Compare applicant's name with credential.

3. **Inspect Check B** (Account ownership) since `data_access == "none"` and `settlement_region == "domestic"`:
   - Call: `inspect("P1", "B")`
   - Compare applicant's entity ID with account owner's.

4. **Submit Report** after inspecting all applicable checks:
   - Call: `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`

## Cautions
- **Attribute combinations**: Ensure all attribute interactions are considered (e.g., `settlement_region` might affect other checks).
- **Defective findings**: Continue inspections even if a defect is found.
- **Tool call budget**: Reserve one call for submission; use remaining calls efficiently.

Current observations and environment feedback always override this skill.