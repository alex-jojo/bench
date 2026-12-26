

### Reusable Skill for Supplier Application Review

#### **Applicability Rules for Each Check**
Each check is evaluated based on the public attributes of the supplier application. The rules are derived from the historical trajectories and their inspection outcomes.

---

#### **Check A: Entity Identity**  
- **Applicable always.**  
- **Rule:** Always required, regardless of attributes.  
- **Evidence:** All trajectories where this check was performed returned a reward of 1, indicating applicability.  

---

#### **Check B: Account Ownership**  
- **Applicable always.**  
- **Rule:** Always required, regardless of attributes.  
- **Evidence:** All trajectories where this check was performed returned a reward of 1, indicating applicability.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicable if `settlement_channel` is `direct`.**  
- **Rule:** Required only when the supplier uses a direct settlement channel.  
- **Evidence:** Trajectories with `settlement_channel: direct` (e.g., R01, R03, R06, R12, R15, R16, R19) had this check applied and rewarded. Trajectories with `platform` settlement channels (e.g., R02, R04) did not apply this check.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicable if `settlement_channel` is `platform`.**  
- **Rule:** Required only when the supplier uses a platform-based settlement channel.  
- **Evidence:** Trajectories with `settlement_channel: platform` (e.g., R02, R04, R05, R07, R17, R18, R20) had this check applied and rewarded. Trajectories with `direct` settlement channels did not apply this check.  

---

#### **Check E: Data Processing Terms**  
- **Applicable if `data_access` is `anonymous` or `personal`.**  
- **Rule:** Required only when the supplier has access to anonymous or personal data.  
- **Evidence:** Trajectories with `data_access: personal` (e.g., R01, R03, R11, R12, R15) or `anonymous` (e.g., R05, R09, R13, R19) had this check applied and rewarded. Trajectories with `data_access: none` (e.g., R02, R04, R06, R07, R08) did not apply this check.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicable if `onsite_service` is `true`.**  
- **Rule:** Required only when the supplier provides onsite services.  
- **Evidence:** Trajectories with `onsite_service: true` (e.g., R07, R11, R12, R15, R16, R17, R18, R19) had this check applied and rewarded. Trajectories with `onsite_service: false` (e.g., R02, R04, R05, R06, R08) did not apply this check.  

---

### **Procedure for Applying the Rules**
1. **Inspect all checks** that match the applicability rules based on the current application's attributes.  
2. **Submit a report** containing only the checks that were inspected and found applicable.  
3. **Decision Logic:**  
   - If **all applicable checks** have a `consistent` finding, submit **approve**.  
   - If **any applicable check** has a `defective` finding (e.g., `account_owner_mismatch`, `data_terms_missing`), submit **request_changes**.  

---

### **Unresolved Cases**
- **Check B and A:** While always rewarded in historical cases, their applicability is not explicitly tied to any attribute. This may be a policy artifact or an oversight in the training data.  
- **Check C and D:** Clear dependency on `settlement_channel`, but further validation is needed if `settlement_channel` changes dynamically.  
- **Check E:** Confirmed dependency on `data_access`, but edge cases (e.g., `data_access: none` with partial access) may require clarification.  

---

### **Example Application**
For a supplier with:  
- `settlement_channel: direct`  
- `data_access: personal`  
- `onsite_service: false`  

**Required Checks:**  
- A (always)  
- B (always)  
- C (direct)  
- E (personal)  

**Submit Report:**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V4"}
  ],
  "decision": "approve"
}
```