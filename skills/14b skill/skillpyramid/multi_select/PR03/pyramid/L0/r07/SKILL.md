---
name: multi-select-pr03-r07
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R07)**
1. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R07, `onsite_service: true` triggered inspection of Check F (`evidence_id: V1`).  
   - **Unresolved**: No evidence for applicability when `onsite_service: false`.

2. **Check B (Account Ownership)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R07, `settlement_channel: platform` triggered Check B (`evidence_id: V4`), revealing an `account_owner_mismatch`.  
   - **Unresolved**: No data on `settlement_channel: direct` or `data_access` dependencies.

3. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is **not "none"** (i.e., "anonymous" or "personal").  
   - **Observation**: In R07, `data_access: anonymous` required Check E (`evidence_id: V3`).  
   - **Unresolved**: No data on `data_access: personal` or interactions with `supplier_tier`.

4. **Check A (Entity Identity)**  
   - **Observation**: Inspected in R07 (`evidence_id: V2`), but no explicit attribute dependency is evident.  
   - **Unresolved**: Cannot confirm if tied to `supplier_tier: premium` (as in R07) or always applicable.

5. **Check C (Direct Settlement Documents)**  
   - **Unresolved**: Not inspected in R07. No conditions inferred.  
6. **Check D (Platform Payment Authorization)**  
   - **Unresolved**: Not inspected in R07. No conditions inferred.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - If `onsite_service: true`, inspect **Check F**.  
   - If `settlement_channel: platform`, inspect **Check B**.  
   - If `data_access ≠ "none"`, inspect **Check E**.  
   - Always inspect **Check A** (tentative; requires confirmation).  

2. **Report findings**:  
   - Include only checks with `reward: 1` or `defective` findings.  
   - Use `request_changes` if any applicable check has a defective finding (e.g., Check B in R07).  

3. **Submit report**:  
   - Use `submit_report` after inspecting all applicable checks.  

---

#### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed; may require further data.  
- **Check C/D**: No observations; applicability unknown.  
- **Interactions**: No evidence of combined attribute rules (e.g., `supplier_tier` + `data_access`).  

**Cite**: Trajectory R07 (steps 1–5).  
**Note**: These rules are provisional and require validation with additional trajectories.
