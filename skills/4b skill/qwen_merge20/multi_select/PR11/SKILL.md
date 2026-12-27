

```markdown
# Supplier Application Check Applicability Skill

## Task Overview
Review the current supplier application and submit a report. Use the `inspect` and `submit_report` tools to evaluate checks based on public attributes and observed evidence. Each check is a Boolean function of at most two public attributes.

## Public Attributes
- **settlement_region**: domestic (domestic payments) / overseas (abroad payments)
- **settlement_channel**: direct (direct payment) / platform (payment through a platform)
- **data_access**: none (no data access) / anonymous (anonymous data access) / personal (personal data access)
- **onsite_service**: true (staff works on-site) / false (all services off-site)
- **supplier_tier**: standard (base tier) / premium (premium tier)

## Application Procedure
1. **Inspect all checks** based on the five public attributes. Each check is independent and may be inspected in any order.
2. **Apply rules** based on the following conditions:
   - **Check A (Entity Identity)**: Always required. No attribute dependency observed in this trajectory.
   - **Check B (Account Ownership)**: Required when `supplier_tier` is **standard**.
   - **Check C (Direct Settlement Documents)**: Required when `settlement_channel` is **direct**.
   - **Check D (Platform Payment Authorization)**: Required when `settlement_channel` is **platform**.
   - **Check E (Data Processing Terms)**: Required when `data_access` is **not none** (i.e., anonymous or personal).
   - **Check F (Onsite Staff Credentials)**: Required when `onsite_service` is **true**.
3. **Submit findings**: Include only applicable checks with their findings and evidence IDs. Use `request_changes` if any finding is defective; otherwise, use `approve`.
4. **Complete remaining checks** even after finding a defect. Reserve one call for the final submission.

## Conditional Rules
- **Check A**: Always required. No attribute dependency observed in this trajectory.
- **Check B**: Required when `supplier_tier` is **standard**.
- **Check C**: Required when `settlement_channel` is **direct**.
- **Check D**: Required when `settlement_channel` is **platform**.
- **Check E**: Required when `data_access` is **not none** (i.e., anonymous or personal).
- **Check F**: Required when `onsite_service` is **true**.

## Unresolved Cases
- **Check A**: No attribute dependency observed in this trajectory. May require further evidence for other scenarios.
- **Check D**: Applicability depends on `settlement_channel` (platform vs. direct), but no evidence confirms this in this case.
- **Check E**: Applicability depends on `data_access` (anonymous/personal), but no evidence confirms this in this case.
- **Check C**: Applicability depends on `settlement_region` and `settlement_channel` (e.g., domestic/direct), but no evidence confirms this in this case.

## Report Submission
- **Include only applicable checks** with their findings and evidence IDs.
- **Decision**:
  - `approve` if all applicable checks are consistent.
  - `request_changes` if any check reveals a defect (e.g., Check B's mismatch).
- **Do not include duplicate or extra checks**. Each check must be inspected exactly once.

## Example Report
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V4"}
  ],
  "decision": "approve"
}
```

## Notes
- **Defective material**: A defective material can still earn a process reward (e.g., Check B was applied and found consistent despite potential defects).
- **Repeated inspections**: Zero rewards for repeated inspections do not confirm inapplicability.
- **Policy compliance**: Each check is a Boolean function of at most two public attributes. Rules are derived from observed evidence and public attributes.
```