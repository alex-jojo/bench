# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications using attribute-driven conditional checks (A-F) based on settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier attributes. Submit a structured report with findings and decision.

## Possible Strategies
1. **Identify applicable checks** based on public attributes using inferred rules from historical trajectories.
2. **Inspect each applicable check** using the `inspect` tool.
3. **Compile findings** into a structured report with evidence IDs.
4. **Submit report** with `approve` if all findings are consistent, otherwise `request_changes`.

## Retrieved Lessons
- **supplier-review-policy-framework**: Attribute-driven conditional check hierarchy and workflow.
- **multi-select-pr03-r13**: Check B is applicable when `settlement_channel = platform` (regardless of `data_access`). Check E is required when `data_access = personal` or `anonymous`.
- **multi-select-pr03-r05**: Check A is always required when `supplier_tier = premium`. Check D is required when `settlement_channel = platform`.

## Execution Checklist
1. **Identify attributes**:
   - `settlement_region = overseas`
   - `settlement_channel = platform`
   - `data_access = personal`
   - `onsite_service = false`
   - `supplier_tier = premium`

2. **Determine applicable checks**:
   - **Check A**: Applicable when `supplier_tier = premium` (observed in r13).
   - **Check B**: Applicable when `settlement_channel = platform` (observed in r13 and r05).
   - **Check D**: Applicable when `settlement_channel = platform` (observed in r04).
   - **Check E**: Applicable when `data_access = personal` (observed in r05 and r06).

3. **Execute inspections**:
   - Call `inspect("P1", "A")`
   - Call `inspect("P1", "B")`
   - Call `inspect("P1", "D")`
   - Call `inspect("P1", "E")`

4. **Compile report**:
   - Include findings and evidence IDs from inspections.
   - If any finding is defective (e.g., `account_owner_mismatch`, `data_terms_missing`), set decision to `request_changes`.

5. **Submit report**:
   - Use `submit_report("P1", report)` with compiled checks and decision.

## Cautions
- **Attribute dependencies**: Ensure checks are applied based on confirmed attribute rules (e.g., Check B is platform-dependent, not data-access-dependent).
- **Defective materials**: Always inspect checks even if material is defective to gather evidence.
- **Call budget**: Limit to 12 calls (4 inspections + 1 submission = 5 calls used).
- **Unresolved dependencies**: If Check A or B show attribute dependencies not confirmed, inspect them if new evidence emerges.

Current observations and environment feedback always override this skill.