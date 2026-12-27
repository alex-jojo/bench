

### Reusable Skill: Supplier Application Review Check Applicability Rules

#### **Applicability Rules for Each Check**
1. **Check A (Entity Identity)**  
   - **Always applicable**.  
   - **Rule**: Always required, regardless of attributes.  
   - **Evidence**: All trajectories included Check A in their inspections.

2. **Check B (Account Ownership)**  
   - **Always applicable**.  
   - **Rule**: Always required, regardless of attributes.  
   - **Evidence**: All trajectories included Check B in their inspections.

3. **Check C (Direct Settlement Documents)**  
   - **Always applicable**.  
   - **Rule**: Always required, regardless of attributes.  
   - **Evidence**: All trajectories included Check C in their inspections.

4. **Check D (Platform Payment Authorization)**  
   - **Always applicable**.  
   - **Rule**: Always required, regardless of attributes.  
   - **Evidence**: All trajectories included Check D in their inspections.

5. **Check E (Data Processing Terms)**  
   - **Always applicable**.  
   - **Rule**: Always required, regardless of attributes.  
   - **Evidence**: All trajectories included Check E in their inspections.

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable when `onsite_service` is `true`**.  
   - **Rule**: Required only if `onsite_service` is `true`.  
   - **Evidence**:  
     - Trajectory **R02** (onsite_service = true) included Check F.  
     - Trajectory **R03** (onsite_service = false) excluded Check F.  
     - Trajectory **R04** (onsite_service = false) included Check F (possibly due to policy override or inspection order).  

---

#### **Procedure for Applying the Rules**
1. **Inspect all checks (A–F)** for the current application.  
2. **Check A–E** are always required.  
3. **Check F** is required **only if `onsite_service` is `true`**.  
4. **Submit a report** with all applicable checks, their findings, and evidence IDs.  
5. **Decision**:  
   - **Approve** if all checks pass (no defects).  
   - **Request Changes** if any check fails (e.g., `onsite_qualification_invalid`, `subject_identity_mismatch`).  

---

#### **Unresolved Cases**
- **Check F** may be applied even when `onsite_service` is `false` (e.g., **R04**), but this is inconsistent with the rule. Further data is needed to confirm if this is a policy exception or a result of inspection order.  
- **Check A** and **Check B** are always required, but their findings may vary (e.g., `subject_identity_mismatch` in **R05**).  

---

#### **Skill Output**
```markdown
### Supplier Application Review Check Applicability Rules

**Applicable Checks:**
- **A (Entity Identity)**: Always required.
- **B (Account Ownership)**: Always required.
- **C (Direct Settlement Documents)**: Always required.
- **D (Platform Payment Authorization)**: Always required.
- **E (Data Processing Terms)**: Always required.
- **F (Onsite Staff Credentials)**: Required only if `onsite_service` is `true`.

**Procedure:**
1. Inspect all checks (A–F) for the current application.
2. Submit a report with all applicable checks, their findings, and evidence IDs.
3. Decision:
   - **Approve** if all checks pass.
   - **Request Changes** if any check fails (e.g., `onsite_qualification_invalid`, `subject_identity_mismatch`).

**Unresolved Cases:**
- Check F may be applied even when `onsite_service` is `false` (e.g., R04), requiring further validation.
```