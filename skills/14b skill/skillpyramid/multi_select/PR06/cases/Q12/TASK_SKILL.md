# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review and report submission based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).

## Possible Strategies
1. Identify checks based on profile attributes using observed patterns from historical trajectories.
2. Execute inspections for applicable checks (A-F) using `inspect(application_id, check_id)`.
3. Compile findings and evidence IDs from inspections.
4. Submit report with `approve` or `request_changes` decision based on findings.

## Retrieved Lessons
- **Check D (Platform payment authorization)** applies when `settlement_channel == "platform"` (R12, R16).
- **Check F (Onsite staff credentials)** applies when `onsite_service == true` (R16, R05).
- **Check C (Direct settlement documents)** applies when `settlement_channel == "direct"` (R14, R04).
- **Check E (Data processing terms)** may apply when `data_access != "none"` (R04, R06).
- **Check A (Entity identity)** and **Check B (Account ownership)** show inconsistent applicability but were required in multiple trajectories (R12, R14, R06).

## Execution Checklist
1. **Identify public attributes** from application profile:
   - `settlement_region`: domestic
   - `settlement_channel`: platform
   - `data_access`: none
   - `onsite_service`: true
   - `supplier_tier`: standard

2. **Determine applicable checks**:
   - **Check D**: `settlement_channel == "platform"` → **Inspect**.
   - **Check F**: `onsite_service == true` → **Inspect**.
   - **Check A**: No clear dependency, but required in historical cases → **Inspect**.
   - **Check B**: No clear dependency, but required in historical cases → **Inspect**.
   - **Check C**: `settlement_channel == "direct"` → **Skip**.
   - **Check E**: `data_access == "none"` → **Skip**.

3. **Execute inspections**:
   - Call `inspect("P1", "D")` for Platform payment authorization.
   - Call `inspect("P1", "F")` for Onsite staff credentials.
   - Call `inspect("P1", "A")` for Entity identity.
   - Call `inspect("P1", "B")` for Account ownership.

4. **Compile findings**:
   - Use returned `finding` and `evidence_id` for each check.
   - If any finding is defective (e.g., `subject_identity_mismatch`), set decision to `request_changes`.

5. **Submit report**:
   - Use `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`.

## Cautions
1. **Attribute-based applicability**: Only inspect checks with confirmed attribute dependencies (e.g., Check D for platform, Check F for onsite_service).
2. **Budget constraints**: Respect the 12-call budget limit; avoid redundant inspections.
3. **Unresolved dependencies**: Check A and B may require inspection even without clear attribute rules (based on historical patterns).
4. **Defective findings**: If any applicable check has a defective finding (e.g., `platform_authorization_invalid`), use `request_changes` in the report.
5. **Data access exclusion**: Skip Check E when `data_access == "none"` (no data processing terms required).

Current observations and environment feedback always override this skill.