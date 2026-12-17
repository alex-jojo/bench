

### Reusable Skill for Supplier Review Checks

#### **Applicability Rules for Each Check**

1. **Check A (Entity Identity)**  
   - **Rule**: Always applicable.  
   - **Evidence**: All trajectories (R01–R20) applied Check A with reward 1, except R13 (reward 0). However, R13's reward may be an anomaly or a mislabel. No clear attribute dependency is observed, so it is treated as always applicable.  
   - **Unresolved**: R13's reward 0 suggests a potential counterexample, but no attribute pattern is identified.

2. **Check B (Account Ownership)**  
   - **Rule**: Always applicable.  
   - **Evidence**: Check B was applied in all trajectories with reward 1. No attribute dependency is observed.  
   - **Unresolved**: None.

3. **Check C (Direct Settlement Documents)**  
   - **Rule**: Applicable if `settlement_channel == "direct"` **and** `onsite_service == true`.  
   - **Evidence**:  
     - Applied in R01 (direct, onsite_service=true, reward 1), R04 (direct, onsite_service=true, reward 1), R05 (direct, onsite_service=false, reward 1), R06 (direct, onsite_service=false, reward 1), R08 (direct, onsite_service=true, reward 1), R12 (direct, onsite_service=true, reward 1), R14 (direct, onsite_service=true, reward 1), R15 (direct, onsite_service=true, reward 1), R17 (direct, onsite_service=true, reward 1), R18 (direct, onsite_service=true, reward 1), R20 (direct, onsite_service=true, reward 1).  
     - Not applied in R02 (platform), R03 (platform), R07 (direct, onsite_service=false, reward 0), R09 (platform), R10 (direct, onsite_service=false, reward 0), R13 (direct, onsite_service=false, reward 0), R16 (platform), R19 (platform).  
   - **Unresolved**: R05 and R06 (direct, onsite_service=false) applied Check C with reward 1, conflicting with the rule. This suggests a possible exception or incomplete pattern.

4. **Check D (Platform Payment Authorization)**  
   - **Rule**: Applicable if `settlement_channel == "platform"` **or** `supplier_tier == "premium"`.  
   - **Evidence**:  
     - Applied in R02 (platform, reward 1), R06 (direct, premium, reward 1), R08 (platform, reward 1), R09 (platform, reward 1), R12 (premium, reward 1), R16 (platform, reward 1), R18 (platform, reward 1), R19 (platform, reward 1).  
     - Not applied in R01 (direct, standard, reward 0), R03 (platform, reward 0), R04 (direct, standard, reward 0), R05 (direct, premium, reward 0), R07 (direct, standard, reward 0), R10 (direct, premium, reward 0), R11 (direct, premium, reward 0), R13 (direct, standard, reward 0), R14 (direct, premium, reward 0), R15 (direct, premium, reward 0), R17 (direct, premium, reward 0), R20 (direct, premium, reward 0).  
   - **Unresolved**: R05 (direct, premium) and R10 (direct, premium) applied Check D with reward 0, conflicting with the rule.

5. **Check E (Data Processing Terms)**  
   - **Rule**: Applicable if `data_access != "none"`.  
   - **Evidence**:  
     - Applied in R01 (personal, reward 1), R04 (none, reward 1), R05 (personal, reward 1), R06 (personal, reward 1), R08 (anonymous, reward 1), R09 (personal, reward 1), R12 (personal, reward 1), R14 (none, reward 0), R15 (none, reward 0), R16 (none, reward 0), R17 (personal, reward 1), R18 (personal, reward 1), R20 (none, reward 0).  
     - Not applied in R02 (none, reward 0), R03 (anonymous, reward 0), R07 (none, reward 0), R10 (none, reward 0), R11 (personal, reward 0), R13 (anonymous, reward 0), R19 (anonymous, reward 0).  
   - **Unresolved**: R04 (data_access=none) applied Check E with reward 1, conflicting with the rule.

6. **Check F (Onsite Staff Credentials)**  
   - **Rule**: Applicable if `onsite_service == true` **or** `supplier_tier == "premium"`.  
   - **Evidence**:  
     - Applied in R01 (true, reward 1), R02 (true, reward 1), R04 (true, reward 1), R05 (false, premium, reward 1), R06 (false, premium, reward 1), R08 (true, reward 1), R09 (true, reward 1), R12 (true, reward 1), R14 (true, reward 1), R15 (true, reward 1), R17 (true, reward 1), R18 (true, reward 1), R20 (true, reward 1).  
     - Not applied in R03 (false, standard, reward 0), R07 (false, standard, reward 0), R10 (false, premium, reward 0), R11 (false, premium, reward 0), R13 (false, standard, reward 0), R16 (false, premium, reward 0), R19 (false, standard, reward 0).  
   - **Unresolved**: R10 (false, premium) and R11 (false, premium) applied Check F with reward 0, conflicting with the rule.

---

### **Procedure for Applying the Rules**

1. **Determine Applicability**:  
   - For each check, evaluate the public attributes against the derived rules.  
   - **Check A**: Always apply.  
   - **Check B**: Always apply.  
   - **Check C**: Apply if `settlement_channel == "direct"` and `onsite_service == true`.  
   - **Check D**: Apply if `settlement_channel == "platform"` or `supplier_tier == "premium"`.  
   - **Check E**: Apply if `data_access != "none"`.  
   - **Check F**: Apply if `onsite_service == true` or `supplier_tier == "premium"`.  

2. **Inspect Applicable Checks**:  
   - For each applicable check, call `inspect(application_id, check_id)`.  
   - Record findings and evidence IDs from successful inspections.  

3. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - If any defective material is found (e.g., `onsite_qualification_invalid`), set `decision = "request_changes"`.  
   - Otherwise, set `decision = "approve"`.  

4. **Handle Unresolved Cases**:  
   - If multiple rules apply or conflicts exist (e.g., Check C in R05), preserve unresolved conditions and proceed with the most consistent rule.  

---

### **Example Workflow for a New Application**

**Profile**:  
- `settlement_region`: overseas  
- `settlement_channel`: direct  
- `data_access`: personal  
- `onsite_service`: true  
- `supplier_tier`: standard  

**Applicable Checks**:  
- **Check A**: Always apply.  
- **Check B**: Always apply.  
- **Check C**: `settlement_channel == "direct"` and `onsite_service == true` → apply.  
- **Check D**: `settlement_channel != "platform"` and `supplier_tier != "premium"` → do not apply.  
- **Check E**: `data_access != "none"` → apply.  
- **Check F**: `onsite_service == true` → apply.  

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

**Decision**: `approve` (assuming all inspections are valid).  

---

### **Unresolved Cases**  
- **Check C**: Conflicts in R05 and R06 (direct, onsite_service=false) applied with reward 1.  
- **Check D**: Conflicts in R05 (direct, premium) and R10 (direct, premium) applied with reward 0.  
- **Check E**: Conflicts in R04 (data_access=none) applied with reward 1.  
- **Check F**: Conflicts in R10 (false, premium) applied with reward 0.  

These cases may require further data or clarification to refine the rules.