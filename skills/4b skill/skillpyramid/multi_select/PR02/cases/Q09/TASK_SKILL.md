# Supplier Application Review Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier application checks based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submit findings with a decision.

## Possible Strategies
1. Identify applicable checks using attribute-based rules from retrieved skills.
2. Inspect applicable checks using the `inspect` tool.
3. Compile findings and submit a report with `submit_report`.

## Retrieved Lessons
- **Check B (Account ownership)**: Applies when `supplier_tier = "standard"` (confirmed in trajectory R14).
- **Check D (Platform payment authorization)**: Applies when `settlement_channel = "platform"` (confirmed in trajectory R14).
- **Check E (Data processing terms)**: Applies when `data_access = "personal"` (confirmed in trajectory R14).
- **Check A (Entity identity)**: Applies when `supplier_tier = "standard"` (confirmed in trajectory R14).

## Execution Checklist
1. **Check A**: Inspect if `supplier_tier = "standard"` (current value: "standard").
2. **Check B**: Inspect if `supplier_tier = "standard"` (current value: "standard").
3. **Check D**: Inspect if `settlement_channel = "platform"` (current value: "platform").
4. **Check E**: Inspect if `data_access = "personal"` (current value: "personal").

## Cautions
- Only inspect checks confirmed by retrieved skills.
- Use `submit_report` after inspecting all applicable checks.
- If any finding is defective (e.g., `subject_identity_mismatch`), use `request_changes`; otherwise, `approve`.