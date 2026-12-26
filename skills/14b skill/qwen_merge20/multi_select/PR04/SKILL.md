

# Supplier Application Review Skill (PR04)

## Application Procedure

1. **Inspect Checks Based on Attributes**:
   - Use `inspect(application_id, check_id)` for checks with confirmed conditions.
   - For **Check C**, inspect if `settlement_channel == "direct"`.
   - For **Check D**, inspect if `settlement_channel == "platform"`.
   - For **Check E**, inspect if `data_access != "none"`.
   - For **Check F**, inspect if `onsite_service == true`.
   - For **Check A** and **Check B**, inspect unconditionally (no attribute dependency confirmed).

2. **Collect Findings**:
   - Record `finding` and `evidence_id` from each inspection.
   - If any finding is defective (e.g., `data_terms_missing`, `onsite_qualification_invalid`), set `decision: "request_changes"`.

3. **Submit Report**:
   - Use `submit_report(application_id, report)` with:
     - `checks`: Array of objects with `check_id`, `finding`, and `evidence_id`.
     - `decision`: `"approve"` if all applicable checks are consistent; `"request_changes"` otherwise.

---

## Conditional Rules

| Check | Applicability Conditions | Notes |
|------|--------------------------|-------|
| **A** (Entity identity) | Always required (no attribute dependency confirmed) | Unresolved: May depend on unobserved attributes (e.g., `supplier_tier`). |
| **B** (Account ownership) | Always required (no attribute dependency confirmed) | Unresolved: May depend on `supplier_tier` or `data_access` (untested). |
| **C** (Direct settlement documents) | `settlement_channel == "direct"` | Unresolved: May also depend on `settlement_region == "overseas"` (unconfirmed). |
| **D** (Platform payment authorization) | `settlement_channel == "platform"` | Confirmed in R05, R07, R13–R18, R20. |
| **E** (Data processing terms) | `data_access != "none"` (i.e., "anonymous" or "personal") | Confirmed in R01–R20. |
| **F** (Onsite staff credentials) | `onsite_service == true` | Confirmed in R01–R20. |

---

## Unresolved Cases

- **Check A and B**: No public attribute dependency confirmed. May be always required or depend on unobserved attributes (e.g., `supplier_tier`, `settlement_region`).
- **Check C**: Dependency on `settlement_region == "overseas"` is untested (R02, R20 suggest this, but not confirmed).
- **Check D**: No inspection data for `settlement_channel == "platform"` in some trajectories (R02–R04, R08–R11).
- **Check E**: Untested for `data_access == "personal"` (R05, R06, R10, R11).
- **Check F**: In R19, applied but omitted from the report (policy violation, not a rule).

---

## Example Report

```json
{
  "checks": [
    {"check_id": "C", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "F", "finding": "onsite_qualification_invalid", "evidence_id": "V3"}
  ],
  "decision": "request_changes"
}
```

**Rationale**:
- **Check C** applied because `settlement_channel == "direct"`.
- **Check E** applied because `data_access == "personal"`.
- **Check F** applied because `onsite_service == true` but had a defective finding.
- **Check D** skipped because `settlement_channel == "direct"`.
- **Check A and B** included unconditionally (no attribute dependency).