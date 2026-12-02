

### Reusable Skill for Supplier Application Review

#### **Applicability Rules for Each Check**

1. **Check A: Entity Identity**  
   - **Always required** regardless of attributes.  
   - **Observation**: All trajectories where Check A was inspected received a reward of `1` on the first valid inspection, indicating it is always applicable.  
   - **Example**:  
     - **Trajectory R01**: `onsite_service: true`, `supplier_tier: standard` → Check A applied.  
     - **Trajectory R11**: `data_access: anonymous` → Check A applied (reward `1`).

2. **Check B: Account Ownership**  
   - **Required when `data_access ≠ "none"`**.  
   - **Observation**:  
     - **Trajectory R02**: `data_access: none` → Check B not required (reward `0`).  
     - **Trajectory R03**: `data_access: anonymous` → Check B applied (reward `1`).  
     - **Trajectory R13**: `data_access: anonymous` → Check B not applied (reward `0`).  
   - **Unresolved**: Conflicting evidence exists for `data_access: anonymous`. Further data is needed to confirm.

3. **Check C: Direct Settlement Documents**  
   - **Required when `settlement_channel == "direct"`**.  
   - **Observation**:  
     - **Trajectory R01**: `settlement_channel: direct` → Check C applied (reward `1`).  
     - **Trajectory R02**: `settlement_channel: platform` → Check C not applied (reward `0`).  

4. **Check D: Platform Payment Authorization**  
   - **Required when `settlement_channel == "platform"`**.  
   - **Observation**:  
     - **Trajectory R02**: `settlement_channel: platform` → Check D applied (reward `1`).  
     - **Trajectory R01**: `settlement_channel: direct` → Check D not applied (reward `0`).  

5. **Check E: Data Processing Terms**  
   - **Required when `data_access ≠ "none"`**.  
   - **Observation**:  
     - **Trajectory R02**: `data_access: none` → Check E not applied (reward `0`).  
     - **Trajectory R01**: `data_access: personal` → Check E applied (reward `1`).  
     - **Trajectory R11**: `data_access: anonymous` → Check E applied (reward `1`).  

6. **Check F: Onsite Staff Credentials**  
   - **Required when `onsite_service == true`**.  
   - **Observation**:  
     - **Trajectory R01**: `onsite_service: true` → Check F applied (reward `1`).  
     - **Trajectory R03**: `onsite_service: false` → Check F not applied (reward `0`).  

---

### **Procedure for Applying the Rules**

1. **Inspect Checks Based on Attributes**  
   - Use the public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) to determine which checks are required.  
   - **Example**:  
     - If `settlement_channel == "direct"`, inspect **Check C**.  
     - If `data_access == "none"`, skip **Check B** and **Check E**.  

2. **Perform Inspections**  
   - For each applicable check, call `inspect(application_id, check_id)` and record the `finding` and `evidence_id`.  
   - **Example**:  
     - If `onsite_service == true`, inspect **Check F**.  

3. **Submit Report**  
   - Include all applicable checks with their findings and evidence IDs.  
   - If any finding is **defective** (e.g., `account_owner_mismatch`, `onsite_qualification_invalid`), submit `decision: "request_changes"`.  
   - If all findings are **consistent**, submit `decision: "approve"`.  

---

### **Unresolved Cases**  
- **Check B**: Ambiguous applicability when `data_access == "anonymous"` (e.g., **Trajectory R13**). Further data is needed to resolve this.  

---

### **Example Submission**  
For an application with:  
- `settlement_channel: direct`  
- `data_access: personal`  
- `onsite_service: true`  

**Required Checks**:  
- **Check A** (always required)  
- **Check C** (`settlement_channel: direct`)  
- **Check E** (`data_access: personal`)  
- **Check F** (`onsite_service: true`)  

**Report**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V4"}
  ],
  "decision": "approve"
}
```