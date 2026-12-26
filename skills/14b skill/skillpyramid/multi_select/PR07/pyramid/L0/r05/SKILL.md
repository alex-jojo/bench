---
name: multi-select-pr07-r05
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R05 (T10)**
**Trajectory ID:** R05  
**Application Attributes:**  
- `settlement_region`: overseas  
- `settlement_channel`: platform  
- `data_access`: anonymous  
- `onsite_service`: false  
- `supplier_tier`: standard  

---

#### **Check A: Entity identity**  
- **Observation:** Applied and rewarded (1).  
- **Evidence:** `applicant_name == credential_name` (both "S1").  
- **Rule Hypothesis:**  
  - **Possibility:** Applies when `settlement_region` is **overseas**.  
  - **Unresolved:** No other data to confirm dependency on attributes.  

---

#### **Check B: Account ownership**  
- **Observation:** Applied and rewarded (1).  
- **Evidence:** Mismatch between `applicant_entity_id` and `account_owner_entity_id`.  
- **Rule Hypothesis:**  
  - **Possibility:** Always applicable (no attribute dependency inferred).  
  - **Unresolved:** No evidence of attribute conditions (e.g., `supplier_tier`, `onsite_service`).  

---

#### **Check C: Direct settlement documents**  
- **Observation:** Not inspected in this trajectory.  
- **Unresolved:** No applicability evidence.  

---

#### **Check D: Platform payment authorization**  
- **Observation:** Applied and rewarded (1).  
- **Evidence:** `authorized_entity_id == applicant_entity_id` and `signature_verified: true`.  
- **Rule Hypothesis:**  
  - **Confirmed:** Applies when `settlement_channel` is **platform**.  

---

#### **Check E: Data processing terms**  
- **Observation:** Applied and rewarded (1).  
- **Evidence:** All required terms (`purpose_limitation`, `access_control`, `deletion`) present.  
- **Rule Hypothesis:**  
  - **Possibility:** Applies when `data_access` is **not "none"** (i.e., "anonymous" or "personal").  

---

#### **Check F: Onsite staff credentials**  
- **Observation:** Not inspected in this trajectory.  
- **Unresolved:** No applicability evidence.  

---

### **Procedure for Applying Rules**
1. **Check D:** If `settlement_channel == platform`, inspect.  
2. **Check E:** If `data_access != none`, inspect.  
3. **Check B:** Always inspect (tentative; requires more data).  
4. **Check A:** Inspect if `settlement_region == overseas` (tentative).  
5. **Other checks (C, F):** No rule inferred; inspect only if attributes suggest relevance (e.g., `onsite_service == true` for F).  

### **Report Submission**  
Include only checks with confirmed applicability (D, E) and tentative checks (A, B) based on current evidence. Use `request_changes` if any finding is defective (e.g., B’s mismatch).  

**Note:** This skill is provisional. Further data is required to confirm rules for checks A, B, C, and F.
