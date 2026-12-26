# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) to determine applicable checks and submit a report.

## Possible Strategies
1. Map profile attributes to applicable checks using observed conditions from historical trajectories
2. Inspect each applicable check using the `inspect` tool
3. Compile findings into a report with decision based on findings

## Retrieved Lessons
- **multi-select-pr07-r03** confirms:
  - Check C applies when `settlement_channel == "direct"`
  - Check E applies when `data_access == "personal"` (but may apply to "anonymous" based on other skills)
  - Check F applies when `onsite_service == true`
  - Check D applies when `settlement_channel == "platform"`
  - Check B may apply to premium tiers but requires more data

- **multi-select-pr07-r17** indicates:
  - Check E may apply when `data_access != "none"` (includes "anonymous")
  - Check B applies when `supplier_tier == "premium"`

- **multi-select-pr07-r20** suggests:
  - Check B may be required for all applications but lacks attribute-based rules

## Execution Checklist
1. **Identify profile attributes**:
   - `settlement_channel: direct`
   - `data_access: anonymous`
   - `supplier_tier: premium`
   - `onsite_service: false`
   - `settlement_region: domestic`

2. **Determine applicable checks**:
   - **Check C (Direct settlement documents)**: Apply since `settlement_channel == "direct"`
   - **Check E (Data processing terms)**: Apply since `data_access != "none"` (based on multi-select-pr07-r17)
   - **Check B (Account ownership)**: Apply since `supplier_tier == "premium"` (based on multi-select-pr07-r17)
   - **Check A (Entity identity)**: Unresolved, but no attribute matches current profile
   - **Check D (Platform payment authorization)**: Not applicable since `settlement_channel != "platform"`
   - **Check F (Onsite staff credentials)**: Not applicable since `onsite_service == false`

3. **Inspect applicable checks**:
   - Use `inspect(application_id, check_id)` for C, E, and B
   - Record findings and evidence IDs from each inspection

4. **Compile report**:
   - Include checks C, E, and B with their findings and evidence IDs
   - If any finding is defective (e.g., `direct_settlement_material_invalid`, `data_terms_missing`, `account_owner_mismatch`), use `decision: request_changes`
   - Otherwise, use `decision: approve`

5. **Submit report**:
   - Use `submit_report(application_id, report)` with compiled findings

## Cautions
- **Check A and B** require additional data for definitive rules (current evidence is inconclusive)
- **Check E** applicability for "anonymous" data access is uncertain but inferred from multi-select-pr07-r17
- **Check B** may be required for all applications, but its dependency on `supplier_tier` is provisional
- **Do not assume** checks apply based solely on check names; use attribute-based rules from historical data

Current observations and environment feedback always override this skill.