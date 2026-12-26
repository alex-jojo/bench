

### Reusable Skill for Supplier Application Review

#### **Applicability Rules for Each Check**
Each check is determined by the public attributes of the supplier application. Below are the rules derived from the historical trajectories:

---

#### **Check A: Entity Identity**
- **Always Required**  
  *No attribute dependency.*  
  **Reason**: Inspected in all trajectories regardless of attributes (e.g., R01, R02, R04, R14, R19).  
  **Evidence**: Trajectory R07 (data_access: none) and R04 (data_access: anonymous) both required this check.

---

#### **Check B: Account Ownership**
- **Always Required**  
  *No attribute dependency.*  
  **Reason**: Inspected in all trajectories (e.g., R01, R02, R03, R14, R19).  
  **Evidence**: Trajectory R14 (account_owner_mismatch) and R02 (consistent) both required this check.

---

#### **Check C: Direct Settlement Documents**
- **Required if** `settlement_channel == "direct"`  
  **Reason**: Inspected only in applications with `settlement_channel == "direct"` (e.g., R02, R06, R11, R16).  
  **Evidence**: Trajectory R01 (settlement_channel: direct, check not performed) and R02 (settlement_channel: direct, check performed).

---

#### **Check D: Platform Payment Authorization**
- **Required if** `settlement_channel == "platform"`  
  **Reason**: Inspected only in applications with `settlement_channel == "platform"` (e.g., R04, R05, R14, R17).  
  **Evidence**: Trajectory R05 (settlement_channel: platform, check performed) and R02 (settlement_channel: direct, check not performed).

---

#### **Check E: Data Processing Terms**
- **Required if** `data_access != "none"`  
  **Reason**: Inspected only when `data_access` was `anonymous` or `personal` (e.g., R02, R03, R06, R15).  
  **Evidence**: Trajectory R01 (data_access: none, check not applicable) and R06 (data_access: personal, check performed).

---

#### **Check F: Onsite Staff Credentials**
- **Required if** `onsite_service == true`  
  **Reason**: Inspected only in applications with `onsite_service == true` (e.g., R02, R03, R08, R12).  
  **Evidence**: Trajectory R14 (onsite_service: true, check not performed) and R02 (onsite_service: true, check performed).

---

#### **Procedure for Applying Rules**
1. **Inspect All Applicable Checks**:
   - For **Check A** and **Check B**, always perform the inspection.
   - For **Check C**, inspect if `settlement_channel == "direct"`.
   - For **Check D**, inspect if `settlement_channel == "platform"`.
   - For **Check E**, inspect if `data_access` is `anonymous` or `personal`.
   - For **Check F**, inspect if `onsite_service == true`.

2. **Submit Report**:
   - Include **only** the checks that were inspected and have a finding.
   - If **any** finding is defective (e.g., `subject_identity_mismatch`, `account_owner_mismatch`), submit **`request_changes`**.
   - Otherwise, submit **`approve`**.

---

#### **Unresolved Cases**
- **Check F**: Trajectory R14 (onsite_service: true) did not inspect Check F. This may indicate a missing inspection, but the rule remains valid as other trajectories confirm the dependency on `onsite_service`.

---

#### **Example Application**
For a new application with:
- `settlement_region: domestic`
- `settlement_channel: direct`
- `data_access: anonymous`
- `onsite_service: true`
- `supplier_tier: standard`

**Required Checks**:
- **A**, **B**, **C**, **E**, **F**  
  (Check D not required as `settlement_channel != platform`).

**Report**:
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "F", "finding": "onsite_qualification_invalid", "evidence_id": "V5"}
  ],
  "decision": "request_changes"
}
```