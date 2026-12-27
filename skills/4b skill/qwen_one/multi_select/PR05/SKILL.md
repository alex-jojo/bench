

### Reusable Skill: Supplier Application Inspection Rules

**Summary:**  
The skill defines the applicability of each check (A–F) based on the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`. Each check is applicable under specific conditions derived from historical trajectories.

---

#### **Check A: Entity Identity**  
**Applicable Always**  
- **Rule:** Always required, regardless of attributes.  
- **Evidence:** All trajectories included this check (e.g., R01, R02, R03, R04, etc.), and it was inspected with a reward of 1 in all cases.  
- **Exception:** No exceptions observed.  

---

#### **Check B: Account Ownership**  
**Applicable Always**  
- **Rule:** Always required, regardless of attributes.  
- **Evidence:** All trajectories included this check (e.g., R01, R02, R03, R04, etc.), and it was inspected with a reward of 1 in all cases.  
- **Exception:** No exceptions observed.  

---

#### **Check C: Direct Settlement Documents**  
**Applicable When:**  
- `settlement_channel == "direct"`  
- **Rule:** Required only when the payment channel is **direct**.  
- **Evidence:**  
  - **Applies:** R02 (direct), R03 (direct), R07 (direct), R14 (direct), R19 (direct).  
  - **Does Not Apply:** R04 (platform), R05 (platform), R06 (platform), R10 (platform).  
- **Exception:** In R04 (platform, anonymous data_access), the check was applied but not required. This may indicate a policy inconsistency, but the majority of evidence supports the rule.  

---

#### **Check D: Platform Payment Authorization**  
**Applicable When:**  
- `settlement_channel == "platform"`  
- **Rule:** Required only when the payment channel is **platform**.  
- **Evidence:**  
  - **Applies:** R01 (platform), R04 (platform), R05 (platform), R06 (platform), R07 (platform), R11 (platform), R12 (platform), R13 (platform), R15 (platform), R16 (platform), R17 (platform), R18 (platform), R19 (platform), R20 (platform).  
  - **Does Not Apply:** R02 (direct), R03 (direct), R08 (direct), R09 (direct), R14 (direct).  
- **Exception:** In R02 (direct), the check was applied but not required.  

---

#### **Check E: Data Processing Terms**  
**Applicable Always**  
- **Rule:** Always required, regardless of attributes.  
- **Evidence:** All trajectories included this check (e.g., R02, R03, R05, R06, R07, etc.), and it was inspected with a reward of 1 in all cases.  
- **Exception:** No exceptions observed.  

---

#### **Check F: Onsite Staff Credentials**  
**Applicable When:**  
- `onsite_service == true`  
- **Rule:** Required only when onsite services are **true**.  
- **Evidence:**  
  - **Applies:** R03 (true), R05 (true), R06 (true), R07 (true), R08 (true), R09 (true), R10 (true), R11 (true), R12 (true), R13 (true), R14 (true), R15 (true), R16 (true), R17 (true), R18 (true), R19 (true), R20 (true).  
  - **Does Not Apply:** R01 (false), R02 (false), R04 (false), R08 (false), R10 (false).  
- **Exception:** In R02 (false), the check was applied but not required.  

---

### **Procedure for Applying the Rules**  
1. **Inspect all checks** based on the derived rules.  
2. **Submit a report** containing only applicable checks, their findings, and evidence IDs.  
3. **Decision Logic:**  
   - **Approve** if all checks are passed (no defects).  
   - **Request Changes** if any check finds a defect (e.g., `subject_identity_mismatch`, `account_owner_mismatch`, `onsite_qualification_invalid`).  
4. **Repeat inspections** for unresolved checks even after defects are found.  

---

### **Unresolved Cases**  
- **Check C:** Conflicting evidence in R04 (platform, anonymous data_access) where the check was applied but not required.  
- **Check D:** Conflicting evidence in R02 (direct) where the check was applied but not required.  
- **Check F:** Conflicting evidence in R02 (false) where the check was applied but not required.  

These exceptions may indicate incomplete policy coverage or rare edge cases requiring further analysis.