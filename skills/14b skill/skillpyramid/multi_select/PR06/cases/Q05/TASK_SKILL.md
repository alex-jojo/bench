# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).

## Possible Strategies
1. Identify checks applicable based on profile attributes using observed rules from historical trajectories.
2. Inspect each applicable check using the inspect function.
3. Compile findings and evidence IDs from inspections.
4. Submit report with decision (approve/request_changes) based on findings.

## Retrieved Lessons
- **Check C (Direct settlement documents)** applies when `settlement_channel == "direct"` (R01, R02, R04, R06).
- **Check F (Onsite staff credentials)** applies when `onsite_service == true` (R01, R02, R04).
- **Check A (Entity identity)** may apply when `supplier_tier == "premium"` (R06).
- Avoid assuming check applicability from check names; strictly follow attribute dependencies.
- Ensure all applicable checks are inspected even if defects are found.

## Execution Checklist
1. **Inspect Check A** if `supplier_tier == "premium"`:
   - Call `inspect(application_id, "A")`.
   - Record finding and evidence_id.

2. **Inspect Check C** if `settlement_channel == "direct"`:
   - Call `inspect(application_id, "C")`.
   - Record finding and evidence_id.

3. **Inspect Check F** if `onsite_service == true`:
   - Call `inspect(application_id, "F")`.
   - Record finding and evidence_id.

4. **Submit report**:
   - Include findings and evidence_ids for applicable checks (A, C, F).
   - Set decision to `approve` if all findings are consistent; `request_changes` if any finding is defective.

## Cautions
- Do not assume check applicability from check names (e.g., Check A may not apply even if "entity" is in the name).
- For unresolved checks (B, D, E), do not inspect unless attributes explicitly trigger them.
- Always complete all applicable checks even if defects are found.
- Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.