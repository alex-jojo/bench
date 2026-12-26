

### Reusable Skill for Supplier Application Review

#### Applicability Rules for Each Check

| Check | Applicability Condition | Supporting Evidence |
|-------|--------------------------|---------------------|
| **A: Entity identity** | **Always required** | Applied in all trajectories (e.g., R01, R04, R05, R19). No exceptions observed. |
| **B: Account ownership** | **Always required** | Applied in all trajectories (e.g., R01, R02, R04, R12). No exceptions observed. |
| **C: Direct settlement documents** | **If `settlement_channel` is `direct`** | Applied in R02 (domestic, direct), R04 (overseas, direct), R13 (domestic, direct), R14 (overseas, direct). Not applied when `settlement_channel` is `platform` (e.g., R01). |
| **D: Platform payment authorization** | **If `settlement_channel` is `platform`** | Applied in R01 (domestic, platform), R03 (overseas, platform), R05 (overseas, platform). Not applied when `settlement_channel` is `direct` (e.g., R02). |
| **E: Data processing terms** | **If `data_access` is `anonymous` or `personal`** | Applied when `data_access` was `anonymous` (R01, R03) or `personal` (R04, R10). Not applied when `data_access` was `none` (R06, R19). |
| **F: Onsite staff credentials** | **If `onsite_service` is `true` AND `supplier_tier` is `premium`** | Applied in R02 (onsite=true, tier=premium), R11 (onsite=true, tier=premium). Not applied when `onsite_service` is `false` (R05) or `supplier_tier` is `standard` (R01). |

---

#### Procedure for Applying Rules and Submitting the Report

1. **Inspect All Applicable Checks**:
   - **Always inspect A and B** (no attribute conditions).
   - **Inspect C if `settlement_channel` is `direct`**.
   - **Inspect D if `settlement_channel` is `platform`**.
   - **Inspect E if `data_access` is not `none`**.
   - **Inspect F if `onsite_service` is `true` and `supplier_tier` is `premium`**.

2. **Collect Findings and Evidence IDs**:
   - For each applicable check, use the returned `finding` and `evidence_id` from the `inspect` tool.

3. **Decision Logic**:
   - Use **`approve`** if all applicable checks have **`consistent`** findings.
   - Use **`request_changes`** if any applicable check has a **defective finding** (e.g., `subject_identity_mismatch`, `onsite_qualification_invalid`).

4. **Submit the Report**:
   - Include only applicable checks with their findings and evidence IDs.
   - Example:  
     ```json
     {
       "checks": [
         {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
         {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
         {"check_id": "C", "finding": "consistent", "evidence_id": "V3"}
       ],
       "decision": "approve"
     }
     ```

---

#### Unresolved Cases

- **Check A and B**: No explicit conditions were observed to exclude them, but their **always required** status is inferred from all trajectories applying them. No counterexamples exist in the data.
- **Check F**: Only applies when both `onsite_service` is `true` and `supplier_tier` is `premium`. No cases where this combination was absent but the check was applied.

---

#### Example Application

For a new application with:
- `settlement_channel`: `platform`
- `data_access`: `anonymous`
- `onsite_service`: `false`
- `supplier_tier`: `standard`

**Applicable Checks**:
- **A, B, D, E** (due to `platform`, `anonymous`, and always required).
- **C, F** are not required (channel is `platform`, not `direct`; `onsite_service` is `false`).

**Report**:
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V3"}
  ],
  "decision": "approve"
}
```