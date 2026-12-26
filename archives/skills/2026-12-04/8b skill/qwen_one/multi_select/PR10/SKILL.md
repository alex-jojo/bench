

### Reusable Skill for Supplier Application Review

#### **Applicability Rules for Checks A–F**

1. **Check A: Entity Identity**  
   - **Applicability Rule**: Always applicable.  
   - **Evidence**: All trajectories (R01–R20) inspected this check with reward 1, regardless of attributes.  
   - **Unresolved**: No counterexamples found; check is always required.

2. **Check B: Account Ownership**  
   - **Applicability Rule**: Required if `supplier_tier == "premium"`.  
   - **Evidence**:  
     - R01–R05, R07–R11, R13–R20: Applied with reward 1 when `supplier_tier == "premium"`.  
     - R06, R12, R19: Applied with reward 0 when `supplier_tier == "standard"`.  
   - **Unresolved**: Conflicting reward in R06 (reward 0) despite `settlement_region == "domestic"` and `settlement_channel == "direct"`. May depend on additional attributes not yet identified.

3. **Check C: Direct Settlement Documents**  
   - **Applicability Rule**: Required if `settlement_channel == "direct"` and `settlement_region == "overseas"`.  
   - **Evidence**:  
     - R01, R02, R04: Applied with reward 0 when `settlement_region == "overseas"` and `settlement_channel == "direct"`.  
     - R14: Applied with reward 1 when `settlement_region == "domestic"` and `settlement_channel == "direct"`.  
   - **Unresolved**: Inconsistent rewards for same attributes (e.g., R01 vs. R14). May depend on `data_access` or `onsite_service`.

4. **Check D: Platform Payment Authorization**  
   - **Applicability Rule**: Required if `settlement_channel == "platform"`.  
   - **Evidence**:  
     - R02, R05, R10, R15, R16, R18, R20: Applied with reward 1 when `settlement_channel == "platform"`.  
     - R06, R07, R08, R09, R11, R12, R13, R14, R17, R19: Applied with reward 0 or not inspected when `settlement_channel != "platform"`.  
   - **Unresolved**: R08 (reward 0) and R10 (reward 0) with `settlement_channel == "direct"`; may involve `data_access` or `supplier_tier`.

5. **Check E: Data Processing Terms**  
   - **Applicability Rule**: Required if `data_access == "personal"` or `data_access == "anonymous"` and `onsite_service == true`.  
   - **Evidence**:  
     - R02, R03, R05, R07, R09, R12, R13, R18: Applied with reward 1 when `data_access == "personal"` or `data_access == "anonymous"` and `onsite_service == true`.  
     - R01, R04, R06, R08, R10, R14, R16, R17, R19: Applied with reward 0 or not inspected when `onsite_service == false`.  
   - **Unresolved**: R05 (reward 1) with `data_access == "anonymous"` and `onsite_service == true`, but R01 (reward 0) with `data_access == "anonymous"` and `onsite_service == false`.

6. **Check F: Onsite Staff Credentials**  
   - **Applicability Rule**: Required if `onsite_service == true`.  
   - **Evidence**:  
     - R03, R07, R09, R10, R11, R15, R16, R18, R20: Applied with reward 1 when `onsite_service == true`.  
     - R01, R02, R04, R05, R06, R08, R12, R13, R14, R17, R19: Applied with reward 0 or not inspected when `onsite_service == false`.  
   - **Unresolved**: R10 (reward 1) with `onsite_service == true` but `settlement_channel == "direct"`; may involve `settlement_region`.

---

### **Procedure for Applying Rules and Submitting the Report**

1. **Determine Applicability**:  
   - For each check, evaluate attributes against the rules above.  
   - **Check A**: Always applicable.  
   - **Check B**: Apply if `supplier_tier == "premium"`.  
   - **Check C**: Apply if `settlement_channel == "direct"` and `settlement_region == "overseas"`.  
   - **Check D**: Apply if `settlement_channel == "platform"`.  
   - **Check E**: Apply if `data_access == "personal"` or `data_access == "anonymous"` and `onsite_service == true`.  
   - **Check F**: Apply if `onsite_service == true`.  

2. **Inspect Relevant Checks**:  
   - Use `inspect(application_id, check_id)` for applicable checks.  
   - Collect findings and evidence IDs from successful inspections.  

3. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Decide `approve` if all findings are consistent; otherwise, `request_changes`.  

4. **Handle Unresolved Cases**:  
   - If multiple rules apply or conflicts exist (e.g., R06 for Check B), inspect additional checks to resolve ambiguity.  

---

### **Example Report for a New Application**

**Application Profile**:  
- `settlement_region`: overseas  
- `settlement_channel`: direct  
- `data_access`: personal  
- `onsite_service`: true  
- `supplier_tier`: premium  

**Applicable Checks**:  
- **Check A** (always applicable)  
- **Check B** (`supplier_tier == "premium"`)  
- **Check C** (`settlement_channel == "direct"` and `settlement_region == "overseas"`)  
- **Check E** (`data_access == "personal"` and `onsite_service == true`)  
- **Check F** (`onsite_service == true`)  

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