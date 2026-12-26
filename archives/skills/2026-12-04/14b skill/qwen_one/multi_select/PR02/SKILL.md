

### Reusable Skill for Supplier Application Review

This skill identifies the conditions under which each check (A–F) is required based on the public attributes of the supplier application. Each check is a Boolean function of at most two attributes, as per the fixed review policy.

---

#### **Applicability Rules**

| Check ID | Applicability Condition                                                                 | Notes/Unresolved Cases                                                                 |
|----------|------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|
| **A**    | Always required.                                                                         | All inspections for Check A received reward `1` in all trajectories.                   |
| **B**    | Always required.                                                                         | All inspections for Check B received reward `1` in all trajectories.                   |
| **C**    | Required when `settlement_channel` is **direct** **and** `data_access` is **not** `none`. | Confirmed by R03 (reward `0`, `data_access=none`) and R14 (reward `1`, `data_access=personal`). |
| **D**    | Required when `settlement_channel` is **platform**.                                     | Confirmed by R04 (reward `1`, `platform`) and R09 (reward `1`, `platform`).            |
| **E**    | Required when `data_access` is **personal** or **anonymous**.                           | Contradictory evidence: R05 (reward `1`, `data_access=none`) and R03 (reward `0`, `data_access=none`). |
| **F**    | Required when `onsite_service` is **true** **and** `supplier_tier` is **premium**.       | Confirmed by R01 (reward `1`, `onsite_service=true`, `premium`) and R14 (reward `0`, `onsite_service=true`, `standard`). |

---

#### **Procedure for Applying Rules**

1. **Inspect All Applicable Checks**:  
   Use the inferred rules to determine which checks are required for the current application.  
   - Always inspect **A** and **B**.  
   - Inspect **C** if `settlement_channel == "direct"` and `data_access != "none"`.  
   - Inspect **D** if `settlement_channel == "platform"`.  
   - Inspect **E** if `data_access == "personal"` or `data_access == "anonymous"`.  
   - Inspect **F** if `onsite_service == true` and `supplier_tier == "premium"`.  

2. **Collect Findings and Evidence IDs**:  
   For each applicable check, record the `finding` and `evidence_id` from the inspection tool response.  

3. **Submit Report**:  
   - If **any** applicable check has a **defective finding** (e.g., `account_owner_mismatch`, `data_terms_missing`), submit `decision: "request_changes"`.  
   - If all applicable checks are consistent, submit `decision: "approve"`.  

---

#### **Unresolved Cases**

- **Check E**:  
  Contradictory evidence exists for `data_access == "none"` (R05: reward `1`, R03: reward `0`). This may indicate an error in the training data or an unaccounted attribute (e.g., `supplier_tier` or `settlement_region`). Further data is needed to resolve this ambiguity.

---

#### **Example Application**

**Application Profile**:  
```json
{
  "settlement_region": "overseas",
  "settlement_channel": "direct",
  "data_access": "personal",
  "onsite_service": true,
  "supplier_tier": "premium"
}
```

**Applicable Checks**:  
- **A**, **B**, **C**, **E**, **F**  
- **D** is not required (`settlement_channel == "direct"`).

**Report**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V5"}
  ],
  "decision": "approve"
}
```

---

#### **Conclusion**

This skill ensures compliance with the fixed review policy by systematically applying attribute-based rules to determine required checks. Unresolved cases (e.g., Check E) highlight the need for further validation with additional data.