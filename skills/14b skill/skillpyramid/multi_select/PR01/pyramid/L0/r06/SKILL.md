---
name: multi-select-pr01-r06
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

**Observed Conditions and Applicability Rules**  
Based on the trajectory **R06** (application `P1`), the following checks were applicable and their conditions inferred:

1. **Check A (Entity identity)**  
   - **Applicable**: Observed as consistent.  
   - **Unresolved**: No explicit attribute dependency identified. May be always required or tied to `supplier_name`/`credential_name` (not public attributes). Further data needed.

2. **Check B (Account ownership)**  
   - **Applicable when**: `data_access` is **personal** (observed in this case).  
   - **Evidence**: Material `M2` confirmed `applicant_entity_id == account_owner_entity_id`.

3. **Check C (Direct settlement documents)**  
   - **Applicable when**: `settlement_channel` is **direct** (observed in this case).  
   - **Evidence**: Material `M3` validated certificate details for direct payments.

4. **Check D (Platform payment authorization)**  
   - **Untested**: Not inspected in this case. Likely required when `settlement_channel` is **platform**, but unconfirmed.

5. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access` is **personal** (observed in this case).  
   - **Evidence**: Material `M5` confirmed presence of purpose limitation, access control, and deletion terms.

6. **Check F (Onsite staff credentials)**  
   - **Untested**: Not inspected in this case. Likely required when `onsite_service` is **true**, but unconfirmed.

---

**Procedure for Future Applications**  
1. **Inspect checks based on attributes**:  
   - If `settlement_channel` is **direct**, inspect **C**.  
   - If `settlement_channel` is **platform**, inspect **D**.  
   - If `data_access` is **personal**, inspect **B** and **E**.  
   - If `onsite_service` is **true**, inspect **F**.  
   - **A** is always inspected (tentative), but further data is required to confirm its dependency.

2. **Submit report**:  
   - Include findings for applicable checks (e.g., `B`, `C`, `E` in this case).  
   - Use `approve` if all findings are consistent; otherwise, `request_changes`.

---

**Unresolved Cases**  
- **Check A**: No attribute dependency confirmed.  
- **Check D and F**: Not tested in this trajectory.  
- **Check B/E**: Confirmed for `data_access: personal`, but may depend on other attributes (e.g., `supplier_tier`).  

**Citations**  
- Trajectory R06, steps 1–5 (checks B, C, E, A).  
- Application attributes: `data_access: personal`, `settlement_channel: direct`, `onsite_service: false`.  

This skill is provisional and requires validation against additional trajectories.
