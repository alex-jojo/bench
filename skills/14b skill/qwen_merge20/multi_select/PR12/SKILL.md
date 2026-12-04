

# Supplier Application Review Skill

## Application Procedure

1. **Identify Public Attributes**: Evaluate the current application's `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.

2. **Apply Conditional Rules**:
   - **Check C**: Inspect if `settlement_channel == "direct"`.
   - **Check D**: Inspect if `settlement_channel == "platform"`.
   - **Check E**: Inspect if `data_access` is **anonymous** or **personal** (not **none**).
   - **Check F**: Inspect if `onsite_service == true`.
   - **Check A & B**: Always inspect regardless of attributes (no attribute dependency confirmed).

3. **Inspect Checks**: Use `inspect(application_id, check_id)` for each applicable check. Record findings and evidence IDs from successful inspections.

4. **Submit Report**:
   - Include all applicable checks with their findings and evidence IDs.
   - Set `decision` to:
     - `request_changes` if any finding is defective (e.g., `inconsistent`).
     - `approve` if all applicable checks are consistent.

---

## Conditional Rules

| Check | Applicability Condition | Notes |
|------|-------------------------|-------|
| **A** | Always required | No attribute dependency confirmed (unresolved). |
| **B** | Always required | No attribute dependency confirmed (unresolved). |
| **C** | `settlement_channel == "direct"` | Not tested for `platform` or other attributes. |
| **D** | `settlement_channel == "platform"` | Not tested for `direct` or other attributes. |
| **E** | `data_access != "none"` (i.e., "anonymous" or "personal") | Untested for `data_access == "none"`. |
| **F** | `onsite_service == true` | Not tested for `onsite_service == false`. |

---

## Unresolved Cases

- **Check A & B**: No attribute dependency confirmed (always required in observed cases, but further data needed).
- **Check C**: Applicability for `settlement_channel == "platform"` is untested.
- **Check D**: Applicability for `settlement_channel == "direct"` is untested.
- **Check E**: Applicability for `data_access == "none"` is untested.
- **Check F**: Applicability for `onsite_service == false` is untested.

---

## Example Report

For an application with:
- `settlement_channel == "platform"`
- `data_access == "anonymous"`
- `onsite_service == true`

**Required Checks**: B, D, E, F.  
**Optional Checks**: A, C (based on attributes).

```json
{
  "checks": [
    {"check_id": "B", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "A", "finding": "consistent", "evidence_id": "V5"}
  ],
  "decision": "approve"
}
```

---

## Notes

- **Always/never rules**: Cannot be inferred from a single example (e.g., A/B may depend on untested attributes).
- **Material defects**: Do not invalidate applicability (e.g., A/B may still apply despite defective findings).
- **Budget constraints**: Prioritize checks with confirmed applicability (C, D, E, F) to avoid exhausting the 12-call limit.