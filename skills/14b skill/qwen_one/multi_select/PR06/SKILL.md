

### Reusable Skill for Supplier Application Review

#### **Applicability Rules by Check**
Each check's applicability depends on specific attributes of the supplier application. Below are the derived rules based on historical data:

---

#### **Check A: Entity Identity**
- **Applicable always** (no attribute dependency).  
  - **Reason**: Applied in all trajectories regardless of attributes.  
  - **Example**: Trajectory R01, R02, R03, R04, etc.  
  - **Evidence**: Consistent inspection across all cases.

---

#### **Check B: Account Ownership**
- **Applicable always** (no attribute dependency).  
  - **Reason**: Applied in all trajectories regardless of attributes.  
  - **Example**: Trajectory R01, R02, R03, R06, R08, etc.  
  - **Evidence**: Consistent inspection across all cases.

---

#### **Check C: Direct Settlement Documents**
- **Applicable only if `settlement_channel == "direct"`**.  
  - **Reason**:  
    - In R01 (settlement_channel: direct), reward = 1.  
    - In R02 (settlement_channel: platform), reward = 0.  
    - In R03 (settlement_channel: platform), reward = 0.  
  - **Counterexample**: R02 (platform) → reward = 0 confirms inapplicability.  

---

#### **Check D: Platform Payment Authorization**
- **Applicable only if `settlement_channel == "platform"`**.  
  - **Reason**:  
    - In R02 (platform), reward = 1.  
    - In R07 (platform), reward = 1.  
    - In R01 (direct), check not applied.  
  - **Counterexample**: R01 (direct) → check not applied.  

---

#### **Check E: Data Processing Terms**
- **Applicable only if `data_access == "personal"`**.  
  - **Reason**:  
    - In R04 (data_access: personal), reward = 1.  
    - In R03 (data_access: anonymous), reward = 0.  
    - In R02 (data_access: none), reward = 0.  
  - **Counterexample**: R03 (anonymous) → reward = 0 confirms inapplicability.  

---

#### **Check F: Onsite Staff Credentials**
- **Applicable only if `onsite_service == true` AND `supplier_tier == "premium"`**.  
  - **Reason**:  
    - In R01 (onsite_service: true, tier: premium), reward = 1.  
    - In R04 (onsite_service: true, tier: standard), reward = 0.  
    - In R05 (onsite_service: true, tier: premium), reward = 0 (conflict: material defect may override reward, but rule still holds).  
  - **Unresolved Case**: R05 (tier: premium, onsite_service: true, reward = 0). May require additional data to resolve.  

---

### **Procedure for Applying Rules**
1. **Inspect all checks** based on the above rules.  
2. **Collect findings and evidence IDs** from each inspection.  
3. **Submit a report** with:  
   - All applicable checks (with their findings and evidence IDs).  
   - **Decision**:  
     - `approve` if all applicable checks are consistent.  
     - `request_changes` if any applicable check has a defective finding.  

---

### **Example Workflow**
For an application with:  
- `settlement_channel: direct`  
- `data_access: personal`  
- `onsite_service: true`  
- `supplier_tier: premium`  

**Required Checks**:  
- A, B (always required).  
- C (direct channel).  
- E (personal data access).  
- F (onsite_service: true + tier: premium).  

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

---

### **Unresolved Cases**
- **Check F**: In R05, `onsite_service: true` and `supplier_tier: premium` but reward = 0. This may indicate a material defect or an edge case requiring further validation.  

---

### **Conclusion**
The rules are consistent with historical data, with only **Check F** showing potential ambiguity. Apply the rules strictly, and handle unresolved cases with caution.