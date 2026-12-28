---
name: multi-select-pr03-r17
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

#### **Check A: Entity Identity**  
**Applicability Rule**:  
- **Applies when** `data_access == "none"`.  
- **Observation**: In the trajectory, `data_access` is "none", and the check was found **consistent** (reward 1).  
- **Untested Possibility**: Could this check depend on `supplier_tier` (e.g., premium)? The trajectory does not provide evidence for this.  
- **Ruled Out**: No evidence suggests it depends on `settlement_region` or `settlement_channel`.  

---

#### **Check B: Account Ownership**  
**Applicability Rule**:  
- **Applies when** `onsite_service == true`.  
- **Observation**: `onsite_service` is `true` in the trajectory, and the check was found **consistent** (reward 1).  
- **Untested Possibility**: Could this depend on `supplier_tier`? The trajectory does not test this.  
- **Ruled Out**: No evidence links this check to `settlement_region` or `settlement_channel`.  

---

#### **Check C: Direct Settlement Documents**  
**Applicability Rule**:  
- **Applies when** `settlement_channel == "direct"`.  
- **Observation**: `settlement_channel` is "platform", and the check was **not applicable** (reward 0).  
- **Untested Possibility**: Could this depend on `settlement_region`? The trajectory does not test this.  
- **Ruled Out**: `settlement_channel` is "platform", so the check is **not applicable**.  

---

#### **Check D: Platform Payment Authorization**  
**Applicability Rule**:  
- **Applies when** `settlement_channel == "platform"`.  
- **Observation**: `settlement_channel` is "platform", and the check was found **consistent** (reward 1).  
- **Untested Possibility**: Could this depend on `settlement_region`? The trajectory does not test this.  
- **Ruled Out**: No evidence suggests it depends on `data_access` or `supplier_tier`.  

---

#### **Check E: Data Processing Terms**  
**Applicability Rule**:  
- **Applies when** `data_access != "none"`.  
- **Observation**: `data_access` is "none", and the check was **not applicable** (reward 0).  
- **Untested Possibility**: Could this depend on `supplier_tier`? The trajectory does not test this.  
- **Ruled Out**: `data_access` is "none", so the check is **not applicable**.  

---

#### **Check F: Onsite Staff Credentials**  
**Applicability Rule**:  
- **Applies when** `onsite_service == true`.  
- **Observation**: `onsite_service` is `true`, and the check was found **consistent** (reward 1).  
- **Untested Possibility**: Could this depend on `supplier_tier`? The trajectory does not test this.  
- **Ruled Out**: No evidence links this check to `settlement_region` or `settlement_channel`.  

---

### **Procedure for Applying Rules**  
1. **For each check**, determine its applicability based on the five public attributes:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
   - Each check depends on **at most two** of these attributes (as per policy).  
2. **Inspect** the check using `inspect(application_id, check_id)` if applicable.  
3. **Submit** findings and evidence IDs via `submit_report(application_id, report)` with the correct decision (`approve` or `request_changes`).  
4. **Include only applicable checks** in the report, using the observed `finding` and `evidence_id` from the trajectory.  

### **Unresolved Cases**  
- **Check A**: Could depend on `supplier_tier` (e.g., premium), but the trajectory does not test this.  
- **Check E**: Could depend on `supplier_tier`, but the trajectory does not test this.  

### **Key Evidence**  
- **Trajectory R17**:  
  - `settlement_channel` = "platform" → Check D applies, Check C does not.  
  - `data_access` = "none" → Check A applies, Check E does not.  
  - `onsite_service` = `true` → Checks B and F apply.  

### **Final Report Example**  
```json
{
  "checks": [
    {"check_id": "D", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "A", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V6"}
  ],
  "decision": "approve"
}
```  

This skill is grounded in the trajectory's observed conditions and adheres to the policy of using at most two public attributes per check.
