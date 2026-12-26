

### Reusable Skill for Supplier Application Review

#### **Check A: Entity Identity**  
**Applicability Rule**: Always applicable.  
**Rule**: `always_required`.  
**Evidence**: Inspected in all trajectories (R01–R20) with reward 1.  
**Unresolved**: No counterexamples found; consistent across all cases.  

---

#### **Check B: Account Ownership**  
**Applicability Rule**: Always applicable.  
**Rule**: `always_required`.  
**Evidence**: Inspected in all trajectories (R01–R20) with reward 1.  
**Unresolved**: No counterexamples found; consistent across all cases.  

---

#### **Check C: Direct Settlement Documents**  
**Applicability Rule**: Required when `settlement_channel == "direct"`.  
**Rule**: `if settlement_channel == "direct"`.  
**Evidence**:  
- **Applicable**: R02 (reward 0, but inspection failed), R04 (reward 0), R10 (reward 1), R14 (reward 0), R16 (reward 1), R20 (reward 1).  
- **Inapplicable**: R01, R03, R05, R06, R07, R08, R09, R11, R12, R13, R15, R17, R18, R19.  
**Unresolved**: Conflicting rewards in R02 and R04 (applicable but reward 0).  

---

#### **Check D: Platform Payment Authorization**  
**Applicability Rule**: Required when `settlement_channel == "platform"`.  
**Rule**: `if settlement_channel == "platform"`.  
**Evidence**:  
- **Applicable**: R01 (reward 1), R03 (reward 1), R04 (reward 1), R06 (reward 1), R07 (reward 1), R08 (reward 1), R09 (reward 1), R11 (reward 1), R12 (reward 1), R14 (reward 0), R15 (reward 1), R17 (reward 1), R18 (reward 1), R19 (reward 1).  
- **Inapplicable**: R02, R05, R06, R10, R13, R16, R20.  
**Unresolved**: R14 (reward 0) contradicts rule.  

---

#### **Check E: Data Processing Terms**  
**Applicability Rule**: Required when `data_access != "none"`.  
**Rule**: `if data_access != "none"`.  
**Evidence**:  
- **Applicable**: R01 (reward 1), R02 (reward 1), R05 (reward 1), R08 (reward 1), R12 (reward 1), R14 (reward 1), R18 (reward 1).  
- **Inapplicable**: R03 (reward 1), R04 (reward 0), R06 (reward 1), R07 (reward 0), R09 (reward 0), R10 (reward 0), R11 (reward 0), R13 (reward 0), R15 (reward 0), R16 (reward 0), R17 (reward 0), R19 (reward 0), R20 (reward 0).  
**Unresolved**: R03 (reward 1) contradicts rule.  

---

#### **Check F: Onsite Staff Credentials**  
**Applicability Rule**: Required when `onsite_service == true`.  
**Rule**: `if onsite_service == true`.  
**Evidence**:  
- **Applicable**: R03 (reward 1), R04 (reward 1), R07 (reward 1), R08 (reward 1), R09 (reward 1), R10 (reward 1), R11 (reward 1), R12 (reward 1), R14 (reward 1), R15 (reward 1), R16 (reward 1), R18 (reward 1), R19 (reward 1).  
- **Inapplicable**: R01, R02, R05, R06, R13, R17, R20.  
**Unresolved**: No contradictions found.  

---

### **Procedure for Applying the Rules**  
1. **Determine Applicability**:  
   - **A, B**: Always required.  
   - **C**: Required if `settlement_channel == "direct"`.  
   - **D**: Required if `settlement_channel == "platform"`.  
   - **E**: Required if `data_access != "none"`.  
   - **F**: Required if `onsite_service == true`.  

2. **Inspect Checks**:  
   - Perform `inspect(application_id, check_id)` for applicable checks.  
   - Use `submit_report` after inspecting all applicable checks, including findings and evidence IDs.  

3. **Decision**:  
   - If any check has a defective finding (e.g., `subject_identity_mismatch`, `account_owner_mismatch`), use `request_changes`.  
   - Otherwise, use `approve`.  

4. **Handle Unresolved Cases**:  
   - For ambiguous rules (e.g., Check C, D, E), inspect all applicable checks to ensure compliance.  

**Note**: Always preserve evidence IDs and findings from inspections. Use `submit_report` only after completing all applicable checks.