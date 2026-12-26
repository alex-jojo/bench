

### Reusable Skill for Supplier Application Review

#### **Applicability Rules for Checks**

| **Check** | **Applicability Condition** | **Notes** |
|----------|-----------------------------|-----------|
| **A: Entity identity** | Always required | No attribute dependency. Always inspect. |
| **B: Account ownership** | Always required | No attribute dependency. Always inspect. |
| **C: Direct settlement documents** | `settlement_channel == "direct"` | Required for direct payments. |
| **D: Platform payment authorization** | `settlement_channel == "platform"` | Required for platform-based payments. |
| **E: Data processing terms** | `data_access == "personal"` | Required when personal data is accessed. |
| **F: Onsite staff credentials** | `onsite_service == true` | Required if onsite staff are involved. |

---

#### **Procedure for Applying Rules and Submitting the Report**

1. **Inspect All Applicable Checks**  
   - Use the above rules to determine which checks apply to the current application based on its attributes.
   - Example: If `settlement_channel == "direct"`, inspect **C**. If `onsite_service == true`, inspect **F**.

2. **Record Findings and Evidence IDs**  
   - For each applicable check, call `inspect(application_id, check_id)` and store the returned `finding` and `evidence_id`.

3. **Submit the Report**  
   - Use `submit_report(application_id, report)` with:
     - `checks`: An array of objects with `check_id`, `finding`, and `evidence_id`.
     - `decision`: `"approve"` if all applicable checks have `finding == "consistent"`, otherwise `"request_changes"`.

4. **Handle Defects**  
   - If any applicable check has a `finding` indicating a defect (e.g., `"account_owner_mismatch"`), submit `"request_changes"` and include the defective check in the report.

---

#### **Key Observations from Trajectories**

- **Check A & B**: Always required regardless of attributes (e.g., R01, R03, R19).
- **Check C**: Required only for `settlement_channel == "direct"` (e.g., R01, R04, R17). Exceptions like R10 and R08 (where `settlement_channel == "direct"` but reward was 0) are unresolved, but the rule aligns with the majority of cases.
- **Check D**: Required only for `settlement_channel == "platform"` (e.g., R02, R09, R15).
- **Check E**: Required only when `data_access == "personal"` (e.g., R01, R05, R12). Conflicts (e.g., R04, R11) remain unresolved.
- **Check F**: Required only when `onsite_service == true` (e.g., R01, R02, R04). Exceptions like R16 (where `onsite_service == false` but reward was 1) are unresolved.

---

#### **Unresolved Cases**
- **Check C**: Some cases with `settlement_channel == "direct"` had reward 0 (e.g., R10, R08). Could depend on additional attributes like `data_access` or `supplier_tier`.
- **Check E**: Some cases with `data_access == "personal"` had reward 0 (e.g., R06, R14). May depend on other attributes or be a policy exception.
- **Check F**: Cases with `onsite_service == false` had reward 1 (e.g., R16). May be a policy exception or require further investigation.

---

#### **Example: Applying Rules to a New Application**
```json
{
  "application_id": "P1",
  "profile": {
    "settlement_region": "overseas",
    "settlement_channel": "direct",
    "data_access": "personal",
    "onsite_service": true,
    "supplier_tier": "premium"
  }
}
```

**Applicable Checks**:
- **A**, **B** (always required).
- **C** (`settlement_channel == "direct"`).
- **F** (`onsite_service == true`).
- **E** (`data_access == "personal"`).

**Report**:
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V6"}
  ],
  "decision": "approve"
}
```

---

**Final Note**: This skill is derived from observed patterns. Unresolved cases (e.g., Check C, E, F) should be validated with additional data or policy clarification.