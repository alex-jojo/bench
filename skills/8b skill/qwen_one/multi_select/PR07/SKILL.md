

### Reusable Skill: Supplier Application Review Policy

#### **Applicability Rules for Checks A–F**
Each check applies based on **at most two attributes** from the five public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`). Rules are inferred from historical trajectories and their reward outcomes.

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Rule**: Irrespective of other attributes, this check is always applicable.  
- **Evidence**: All trajectories (R01–R20) inspected this check with reward `1`.  
- **Trajectory**: R01, R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20.  

---

#### **Check B: Account Ownership**  
- **Applicability**: Always required.  
- **Rule**: Irrespective of other attributes, this check is always applicable.  
- **Evidence**: All trajectories (R01–R20) inspected this check with reward `1`.  
- **Trajectory**: R01, R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Required **only if** `settlement_channel` is `direct`.  
- **Rule**:  
  - **Applicable** if `settlement_channel == "direct"`.  
  - **Not applicable** if `settlement_channel == "platform"` or `settlement_channel == "overseas"`.  
- **Evidence**:  
  - **Applicable**: R01 (direct), R03 (direct), R06 (direct), R12 (direct), R16 (direct), R19 (direct).  
  - **Not applicable**: R02 (platform), R04 (platform), R05 (platform), R08 (platform), R13 (platform), R18 (platform).  
- **Trajectory**: R01, R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Required **only if** `settlement_channel` is `platform`.  
- **Rule**:  
  - **Applicable** if `settlement_channel == "platform"`.  
  - **Not applicable** if `settlement_channel == "direct"` or `settlement_channel == "overseas"`.  
- **Evidence**:  
  - **Applicable**: R02 (platform), R04 (platform), R05 (platform), R07 (platform), R11 (platform), R14 (platform), R15 (platform), R17 (platform), R18 (platform), R20 (platform).  
  - **Not applicable**: R01 (direct), R03 (direct), R06 (direct), R08 (direct), R09 (direct), R10 (direct), R12 (direct), R13 (direct), R16 (direct), R19 (direct).  
- **Trajectory**: R01, R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Required **only if** `data_access` is not `none`.  
- **Rule**:  
  - **Applicable** if `data_access == "personal"` or `data_access == "anonymous"`.  
  - **Not applicable** if `data_access == "none"`.  
- **Evidence**:  
  - **Applicable**: R01 (personal), R03 (personal), R05 (anonymous), R06 (personal), R07 (personal), R09 (anonymous), R11 (personal), R12 (personal), R14 (personal), R15 (personal), R16 (personal), R17 (personal), R18 (anonymous), R19 (anonymous), R20 (anonymous).  
  - **Not applicable**: R02 (none), R04 (none), R08 (none), R10 (none), R13 (none), R19 (anonymous, but check E was applied; however, in R19, the finding was `data_terms_missing`, which is a material defect but does not affect applicability).  
- **Trajectory**: R01, R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required **only if** `onsite_service` is `true`.  
- **Rule**:  
  - **Applicable** if `onsite_service == "true"`.  
  - **Not applicable** if `onsite_service == "false"`.  
- **Evidence**:  
  - **Applicable**: R07 (true), R11 (true), R12 (true), R14 (true), R15 (true), R16 (true), R17 (true), R18 (true), R19 (true).  
  - **Not applicable**: R01 (false), R02 (false), R03 (false), R04 (false), R05 (false), R06 (false), R08 (false), R09 (false), R10 (false), R13 (false), R20 (false).  
- **Trajectory**: R01, R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20.  

---

#### **Procedure for Applying the Rules**  
1. **Extract Attributes**: From the supplier application, identify `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  
2. **Determine Applicable Checks**:  
   - **Always required**: A, B.  
   - **Conditional**:  
     - C: `settlement_channel == "direct"`.  
     - D: `settlement_channel == "platform"`.  
     - E: `data_access != "none"`.  
     - F: `onsite_service == "true"`.  
3. **Inspect Applicable Checks**: Use `inspect()` for each applicable check.  
4. **Submit Report**: Include all applicable checks with findings and evidence IDs.  
   - If any check has a **defective material** (e.g., `direct_settlement_material_invalid`), use `request_changes`.  
   - If all checks are valid, use `approve`.  

---

#### **Unresolved Cases**  
- **Check E**: In R19, `data_access == "anonymous"` (applicable), but the finding was `data_terms_missing` (a material defect). This does not affect applicability but highlights a material issue.  
- **Check C/D**: No conflicting evidence; rules are consistent across trajectories.  

---

#### **Final Skill Summary**  
```markdown
Reusable Skill: Supplier Application Review Policy

- **Check A (Entity Identity)**: Always required.
- **Check B (Account Ownership)**: Always required.
- **Check C (Direct Settlement Documents)**: Required if `settlement_channel == "direct"`.
- **Check D (Platform Payment Authorization)**: Required if `settlement_channel == "platform"`.
- **Check E (Data Processing Terms)**: Required if `data_access != "none"`.
- **Check F (Onsite Staff Credentials)**: Required if `onsite_service == "true"`.

Procedure:
1. Extract `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.
2. Apply rules to determine applicable checks.
3. Inspect each applicable check using `inspect()`.
4. Submit findings and decision via `submit_report()`.
```