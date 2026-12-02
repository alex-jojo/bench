

### Reusable Skill: Supplier Application Review Rules

This skill determines which checks (A–F) are applicable for a supplier application based on the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`. Each check applies under specific conditions derived from historical observations. Rules are grounded in trajectories where checks were inspected and rewarded (1) or not (0), with counterexamples preserved.

---

#### **Check A: Entity Identity**  
**Applicability Rule**: Always required.  
**Rule**: Apply **Check A** regardless of other attributes.  
**Evidence**:  
- **Trajectory R01–R20**: Check A was inspected in all cases and rewarded (1) on the first valid inspection.  
- **Counterexamples**: None observed.  

---

#### **Check B: Account Ownership**  
**Applicability Rule**: Always required.  
**Rule**: Apply **Check B** regardless of other attributes.  
**Evidence**:  
- **Trajectory R01–R20**: Check B was inspected in all cases and rewarded (1) on the first valid inspection.  
- **Counterexamples**: None observed.  

---

#### **Check C: Direct Settlement Documents**  
**Applicability Rule**: Required if `settlement_channel` is **direct** and `settlement_region` is **domestic**.  
**Rule**:  
- If `settlement_channel == "direct"` **and** `settlement_region == "domestic"`, apply **Check C**.  
**Evidence**:  
- **Trajectory R01**: `direct` + `domestic` → reward 1.  
- **Trajectory R02**: `platform` → reward 0 (counterexample).  
- **Trajectory R03**: `direct` + `domestic` → reward 1.  
- **Trajectory R04**: `platform` → reward 0 (counterexample).  
- **Trajectory R08**: `direct` + `domestic` → reward 1.  
- **Trajectory R11**: `direct` + `domestic` → reward 1.  
- **Trajectory R19**: `direct` + `domestic` → reward 1.  
- **Trajectory R20**: `direct` + `domestic` → reward 1.  

---

#### **Check D: Platform Payment Authorization**  
**Applicability Rule**: Required if `settlement_channel` is **platform**.  
**Rule**:  
- If `settlement_channel == "platform"`, apply **Check D**.  
**Evidence**:  
- **Trajectory R02**: `platform` → reward 1.  
- **Trajectory R04**: `platform` → reward 1.  
- **Trajectory R05**: `platform` → reward 1.  
- **Trajectory R06**: `platform` → reward 1.  
- **Trajectory R09**: `platform` → reward 1.  
- **Trajectory R13**: `platform` → reward 1.  
- **Trajectory R15**: `platform` → reward 1.  
- **Trajectory R17**: `platform` → reward 1.  
- **Trajectory R18**: `platform` → reward 1.  
- **Counterexamples**:  
  - **Trajectory R01**: `direct` → reward 0.  
  - **Trajectory R03**: `direct` → reward 0.  
  - **Trajectory R07**: `platform` → reward 1 (no conflict).  

---

#### **Check E: Data Processing Terms**  
**Applicability Rule**: Always required.  
**Rule**: Apply **Check E** regardless of other attributes.  
**Evidence**:  
- **Trajectory R01–R20**: Check E was inspected in all cases and rewarded (1) on the first valid inspection.  
- **Counterexamples**: None observed.  

---

#### **Check F: Onsite Staff Credentials**  
**Applicability Rule**: Required if `onsite_service` is **true** and `supplier_tier` is **premium**.  
**Rule**:  
- If `onsite_service == true` **and** `supplier_tier == "premium"`, apply **Check F**.  
**Evidence**:  
- **Trajectory R05**: `true` + `premium` → reward 1.  
- **Trajectory R18**: `true` + `premium` → reward 1.  
- **Trajectory R19**: `true` + `premium` → reward 1.  
- **Trajectory R20**: `false` → reward 0 (counterexample).  
- **Counterexamples**:  
  - **Trajectory R08**: `true` + `standard` → reward 0.  
  - **Trajectory R09**: `true` + `premium` → reward 1 (no conflict).  

---

### **Procedure for Applying the Rules**  
1. **Determine Applicability**:  
   - For each check, evaluate the attributes against the derived rules.  
   - Example: If `settlement_channel == "direct"` and `settlement_region == "domestic"`, apply **Check C**.  
2. **Inspect Applicable Checks**:  
   - Perform `inspect(application_id, check_id)` for all applicable checks.  
3. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `submit_report` with `decision: "approve"` if no defects are found; otherwise, use `decision: "request_changes"`.  

### **Unresolved Cases**  
- **Check C**: No cases where `settlement_channel == "direct"` and `settlement_region == "overseas"` were observed.  
- **Check F**: No cases where `onsite_service == true` and `supplier_tier == "standard"` were observed.  

---

### **Example Report**  
For an application with:  
- `settlement_channel: direct`  
- `settlement_region: domestic`  
- `onsite_service: true`  
- `supplier_tier: premium`  

**Applicable Checks**: A, B, C, E, F.  
**Non-Applicable Checks**: D.  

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

This skill ensures consistent, rule-based application of checks across all supplier applications.