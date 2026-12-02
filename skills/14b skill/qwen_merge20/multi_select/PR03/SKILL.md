

# Supplier Application Review Skill (Instance PR03)

## Application Procedure

1. **Identify Public Attributes**  
   Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.

2. **Select Applicable Checks**  
   Use the following rules to determine which checks to inspect:
   - **Check C**: If `settlement_channel == "direct"` → inspect.
   - **Check D**: If `settlement_channel == "platform"` → inspect.
   - **Check E**: If `data_access != "none"` (i.e., "anonymous" or "personal") → inspect.
   - **Check F**: If `onsite_service == true` → inspect.
   - **Check A**: Always inspect (no attribute dependency confirmed).
   - **Check B**: Always inspect (no attribute dependency confirmed).

3. **Inspect Checks**  
   Use the `inspect` tool for each applicable check. Record the `finding` and `evidence_id` from the tool response.

4. **Submit Report**  
   - Include all applicable checks with their `finding` and `evidence_id`.  
   - Use `approve` if all findings are "consistent".  
   - Use `request_changes` if any finding is "defective" (e.g., `account_owner_mismatch`, `data_terms_missing`).

---

## Conditional Rules

| **Check** | **Applicability Condition** | **Evidence** |
|----------|-----------------------------|--------------|
| **C** | `settlement_channel == "direct"` | Confirmed in R04, R05, R15 (reward=1 when `settlement_channel: direct`). |
| **D** | `settlement_channel == "platform"` | Confirmed in R04, R05, R15 (reward=1 when `settlement_channel: platform`). |
| **E** | `data_access != "none"` (i.e., "anonymous" or "personal") | Confirmed in R04, R05, R08, R15 (reward=1 for `data_access: personal` or `anonymous`). |
| **F** | `onsite_service == true` | Confirmed in R04, R05, R15, R17 (reward=1 when `onsite_service: true`). |
| **A** | Always required (no attribute dependency) | Observed in R01, R02, R03, R05, R08, R15, R19 (reward=1 in all cases). |
| **B** | Always required (no attribute dependency) | Observed in R01, R02, R03, R05, R08, R15, R19 (reward=1 in all cases). |

---

## Unresolved Cases

- **Check A and B**: No attribute dependency confirmed. While always applied in observed trajectories, their conditions remain unresolved. Further data is needed to confirm if they are universally required or depend on other attributes (e.g., `supplier_tier`, `settlement_region`).
- **Check C and D**: Confirmed to be mutually exclusive based on `settlement_channel`, but no data exists for `settlement_channel == "platform"` in Check C or `settlement_channel == "direct"` in Check D.
- **Check E**: Confirmed for `data_access: personal` and `anonymous`, but no data for `data_access: none` to confirm inapplicability.
- **Check F**: Confirmed for `onsite_service: true`, but no data for `onsite_service: false` to confirm inapplicability.

---

## Example Report

```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V2"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "data_terms_missing", "evidence_id": "V4"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V5"}
  ],
  "decision": "request_changes"
}
```

**Note**: This report includes all applicable checks based on the application's attributes and findings. `request_changes` is used due to the defective finding in Check B.