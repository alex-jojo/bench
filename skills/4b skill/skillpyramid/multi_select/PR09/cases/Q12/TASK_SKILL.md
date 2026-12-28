# Supplier Review Check Applicability Based on Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications to determine which review checks (A–F) are applicable based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. Map each check (A–F) to relevant attributes based on the fixed review policy.
2. Apply checks if they meet the attribute-based condition.
3. Use findings and evidence IDs from successful inspections.
4. Submit a report with applicable checks, their findings, and evidence IDs.
5. Use `approve` if all applicable checks are consistent, or `request_changes` if any check shows a defect.

## Retrieved Lessons
- **Check D (Platform Payment Authorization)**: Applies when `settlement_channel` is **platform**.
- **Check F (Onsite Staff Credentials)**: Applies when `onsite_service` is **true**.
- **Check A (Entity Identity)**: Always required, regardless of attributes (as per policy).

## Execution Checklist
1. **Check A**: Always required. Verify entity identity consistency.
2. **Check D**: Required when `settlement_channel` is **platform**.
3. **Check F**: Required when `onsite_service` is **true**.

## Cautions
- **Check A**: May not apply if not tied to any attribute, but policy requires it always.
- **Check E**: Not applicable here as `data_access` is **none** (requires **personal**).
- **Check B**: Not applicable here as `supplier_tier` is **standard** (requires **premium**).
- **Check C**: Not applicable here as `settlement_channel` is **platform** (requires **direct**).

Current observations and environment feedback always override this skill.