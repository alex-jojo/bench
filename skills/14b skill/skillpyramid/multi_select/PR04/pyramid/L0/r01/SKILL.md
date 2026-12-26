---
name: multi-select-pr04-r01
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### Applicability Rules (Based on Trajectory R01)

| Check | Applicability Conditions | Observations | Notes |
|------|--------------------------|--------------|-------|
| **A** (Entity identity) | **Unknown** (no attribute correlation observed) | Applied in this case (reward=1), but no attributes directly tied to its applicability. | Requires further data to determine dependency. |
| **B** (Account ownership) | **Unknown** (no attribute correlation observed) | Applied (reward=1), but no attributes directly tied to its applicability. | Requires further data to determine dependency. |
| **C** (Direct settlement documents) | **settlement_channel = "direct"** | Applied (reward=1) in this case. | Evidence rules out applicability when settlement_channel is not direct. |
| **D** (Platform payment authorization) | **settlement_channel = "platform"** | **Did not apply** (reward=0) in this case (settlement_channel = "direct"). | Evidence rules out applicability for direct settlements; untested for platform settlements. |
| **E** (Data processing terms) | **data_access = "personal"** | Applied (reward=1) in this case. | Untested for "anonymous" or "none"; may apply to data_access ≠ "none". |
| **F** (Onsite staff credentials) | **onsite_service = true** | **Did not apply** (reward=0) in this case (onsite_service = false). | Evidence rules out applicability when onsite_service is false; untested when true. |

---

#### Key Findings from Observations

1. **Settlement Channel Rules**:
   - **Check C** applies **only when** `settlement_channel = "direct"` (confirmed in R01).
   - **Check D** does **not apply** when `settlement_channel = "direct"` (R01, reward=0). Unproven for `platform`.

2. **Onsite Service Rules**:
   - **Check F** does **not apply** when `onsite_service = false` (R01, reward=0). Unproven for `true`.

3. **Data Access Rules**:
   - **Check E** applies when `data_access = "personal"` (R01). Unproven for "anonymous" or "none".

4. **Unresolved Dependencies**:
   - **Checks A and B** have no observed attribute dependencies. Their applicability cannot be generalized from this single example.

---

#### Procedure for Applying Rules

1. **Inspect Checks Based on Attributes**:
   - Use `inspect` for **C** if `settlement_channel = "direct"`.
   - Use `inspect` for **D** if `settlement_channel = "platform"`.
   - Use `inspect` for **F** if `onsite_service = true`.
   - Use `inspect` for **E** if `data_access = "personal"`.

2. **Handle Unresolved Checks**:
   - **A** and **B** must be inspected **always** (no rule to skip them), but their applicability is not tied to attributes in this data.

3. **Submit Report**:
   - Include only checks that were **successfully inspected** (with `reward=1` or `reward=0` from first valid inspection).
   - Use `submit_report` with findings and evidence IDs from valid inspections.
   - If any check returns `finding = "defective"`, set `decision = "request_changes"`.

---

#### Limitations and Unresolved Cases

- **Single-Example Constraints**: 
  - No rule can be declared "always" or "never" required without more data.
  - **Check D** may apply in other scenarios (e.g., `settlement_channel = "platform"`), but this is untested.
  - **Check E** may apply to `data_access = "anonymous"` or `data_access = "none"` (untested).

- **Alternative Explanations**:
  - **Checks A and B** might depend on attributes not observed here (e.g., `supplier_tier`, `settlement_region`), but this cannot be confirmed.

---

#### Example Report for Application P1

```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V6"}
  ],
  "decision": "approve"
}
```

**Rationale**: 
- **Check F** was skipped (onsite_service = false).
- **Check D** was skipped (settlement_channel = direct).
