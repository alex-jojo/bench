---
name: multi-select-pr03-r20
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Inferred from Trajectory R20**
1. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Evidence**: In R20, `onsite_service` was `true`, and the check was applied (reward = 1).  
   - **Unresolved**: No evidence for when `onsite_service` is false.  

2. **Check B (Account Ownership)**  
   - **Possibly applicable when**: `data_access` is **personal**.  
   - **Evidence**: In R20, `data_access` was `personal`, and the check was applied (reward = 1).  
   - **Unresolved**: No data to confirm if this rule holds for other `data_access` values (e.g., `anonymous` or `none`).  

3. **Check A (Entity Identity)**  
   - **Unresolved**: No attributes directly linked to its applicability. Applied in R20 regardless of attributes.  
   - **Unresolved**: No evidence to determine dependency on any attributes.  

4. **Checks C, D, E**  
   - **Untested**: Not inspected in R20. No evidence to infer applicability rules.  

---

#### **Procedure for Applying Rules**
1. **Inspect Check F** if `onsite_service` is **true**.  
2. **Inspect Check B** if `data_access` is **personal** (provisional).  
3. **Inspect Check A** unconditionally (no attribute dependency observed).  
4. **Skip Checks C, D, E** unless additional attributes are known.  

---

#### **Report Submission**
- Include findings from applicable checks (e.g., Check A: consistent, Check B: account_owner_mismatch, Check F: consistent).  
- Use `request_changes` if any finding is defective (e.g., Check B’s mismatch).  
- Do not include untested checks (C, D, E) unless new evidence emerges.  

---

#### **Caveats**
- **Unresolved Conditions**:  
  - Check B’s dependency on `data_access` is provisional.  
  - Check A’s applicability is unexplained by attributes.  
  - No data for Checks C, D, E.  
- **Single Example Limitation**: R20 does not establish universal rules (e.g., "always required" or "never required").  
- **Preserve Alternatives**: Other attribute combinations (e.g., `data_access` = `anonymous`) may trigger checks not tested here.  

**Trajectory Reference**: R20 (steps 1–4).
