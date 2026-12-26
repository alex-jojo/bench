# Supplier Application Review Policy (PR01_multi_v1)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier review based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) to determine applicable checks and submit a report with approve or request_changes decision.

## Possible Strategies
1. **Attribute-based check selection**:
   - Use retrieved skill rules to determine which checks (A-F) apply to the current application.
   - Inspect checks in parallel if attributes allow multiple checks to apply simultaneously.

2. **Conditional inspection**:
   - For checks with known attribute dependencies (e.g., Check C requires direct settlement_channel), inspect only when attributes match.
   - For checks with unresolved dependencies (e.g., Check B), inspect as a precaution if attributes fall within observed ranges.

3. **Report compilation**:
   - Include findings and evidence IDs from successful inspections.
   - Use `approve` if all applicable checks are consistent; otherwise use `request_changes`.

## Retrieved Lessons
- **multi-select-pr08-r11** confirms Check C applies when `settlement_channel == "direct"` (current application: direct).
- **multi-select-pr08-r17** confirms Check A applies when `onsite_service == true` (current application: true).
- **multi-select-pr08-r15** confirms Check E does not apply when `data_access == "none"` (current application: none).
- **multi-select-pr08-r06** suggests Check B may apply universally, but other skills link it to `settlement_region == "overseas"` (current application: domestic, so likely inapplicable).

## Execution Checklist
1. **Identify applicable checks**:
   - **Check A (Entity identity)**: Apply when `supplier_tier == "standard"` (current: standard) ✅
   - **Check C (Direct settlement documents)**: Apply when `settlement_channel == "direct"` (current: direct) ✅
   - **Check F (Onsite staff credentials)**: Apply when `onsite_service == true` (current: true) ✅
   - **Check B (Account ownership)**: Apply when `settlement_region == "overseas"` (current: domestic) ❌
   - **Check D (Platform payment authorization)**: Apply when `settlement_channel == "platform"` (current: direct) ❌
   - **Check E (Data processing terms)**: Do not apply when `data_access == "none"` (current: none) ❌

2. **Inspect applicable checks**:
   - Call `inspect(application_id, "A")`, `inspect(application_id, "C")`, and `inspect(application_id, "F")`.
   - Collect findings and evidence IDs from successful inspections.

3. **Submit report**:
   - If all applicable checks return "consistent" findings, use `decision: "approve"`.
   - If any applicable check returns "defective", use `decision: "request_changes"`.

## Cautions
- **Do not assume check applicability based on check names** (e.g., Check A is not automatically required for all applications).
- **Verify attribute dependencies** explicitly using retrieved skill rules (e.g., Check C requires direct settlement_channel).
- **Inspect all applicable checks** even if a defect is found (e.g., continue inspecting Check F even if Check A has a defect).
- **Reserve one call for final submission** to avoid exhausting the tool_call_budget.

Current observations and environment feedback always override this skill.