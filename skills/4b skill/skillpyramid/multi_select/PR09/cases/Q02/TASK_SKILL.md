# Supplier Review Check Applicability and Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by applying checks (A–F) based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Submit a report with findings and evidence IDs, using `approve` or `request_changes` based on consistency.

## Possible Strategies
1. **Identify applicable checks** using attribute-based rules from retrieved skills.
2. **Inspect each applicable check** to determine findings and evidence IDs.
3. **Submit a report** with findings, ensuring all applicable checks are included even if defects are found.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always applies if `data_access = "anonymous"`. Found consistent in this case.
- **Check B (Account Ownership)**: Always applies if `supplier_tier = "premium"`. Found consistent.
- **Check C (Direct Settlement Documents)**: Always applies if `settlement_channel = "direct"`. Found invalid (material invalid).
- **Check F (Onsite Staff Credentials)**: Only applies if `onsite_service = true`. Not applicable here.

## Execution Checklist
- **Check A**: Inspect to confirm entity identity consistency (evidence_id: M1).
- **Check B**: Inspect to confirm account ownership consistency (evidence_id: M2).
- **Check C**: Inspect to verify direct settlement document validity (evidence_id: M3).
- **Check D**: Not applicable (settlement_region is domestic).
- **Check E**: Not applicable (data_access is anonymous).
- **Check F**: Not applicable (onsite_service is false).

## Cautions
- Complete all applicable checks even if defects are found.
- Use `request_changes` if any check shows inconsistency (e.g., Check C's invalid material).
- Ensure evidence IDs are correctly linked to findings from inspect calls.
- Adhere to the fixed review policy: checks depend on at most two attributes.

Current observations and environment feedback always override this skill.