# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by applying attribute-based check rules to determine applicable verification steps, inspect required materials, and submit a decision based on findings.

## Possible Strategies
1. Use attribute combinations to determine applicable checks
2. Inspect required materials for each applicable check
3. Compile findings and evidence IDs
4. Submit a decision (approve/request_changes) based on results

## Retrieved Lessons
- **Check Applicability Rules**: 
  - Check F (Onsite Staff Credentials) applies when `onsite_service == "true"` and `supplier_tier == "premium"`
  - Check B (Account Ownership) applies when `supplier_tier == "premium"`
  - Check E (Data Processing Terms) applies when `data_access == "personal"`
  - Check C (Direct Settlement Documents) applies when `settlement_channel == "direct"`
  - Check D (Platform Payment Authorization) applies when `settlement_channel == "platform"`
  - Check A (Entity Identity) is always applicable

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check A (Entity Identity): Always applicable
   - Check C (Direct Settlement Documents): `settlement_channel == "direct"` matches current profile
   - Other checks (B, D, E, F) do not apply due to attribute mismatches

2. **Inspect Checks**:
   - Call `inspect("P1", "A")` for Entity Identity
   - Call `inspect("P1", "C")` for Direct Settlement Documents

3. **Submit Report**:
   - Include findings from checks A and C
   - Use `approve` if all findings are consistent
   - Use `request_changes` if any finding is defective

## Cautions
- Attribute combinations may affect check applicability in non-obvious ways
- Some checks may require material inspection even if attributes suggest they should apply
- Policy rules take precedence over intuitive assumptions about check requirements

Current observations and environment feedback always override this skill.