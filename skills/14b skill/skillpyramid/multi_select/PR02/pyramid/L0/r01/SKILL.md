---
name: multi-select-pr02-r01
description: |
  Provisional Skill for Supplier Review
---

### Provisional Skill for Supplier Review

#### **Applicability Rules Derived from Trajectory R01**
1. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R01, `onsite_service: true` triggered inspection of Check F. The finding was "consistent" with evidence `V1`.  
   - **Unresolved**: No data on whether this rule holds for `onsite_service: false`.

2. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In R01, `data_access: personal` triggered inspection of Check E. The finding was "consistent" with evidence `V3`.  
   - **Unresolved**: No data on whether this rule holds for `data_access: anonymous` or `none`.

3. **Check B (Account Ownership)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In R01, `data_access: personal` triggered inspection of Check B. The finding was "consistent" with evidence `V2`.  
   - **Unresolved**: No data on whether this rule holds for `data_access: anonymous` or `none`.

4. **Check C (Direct Settlement Documents)**  
   - **No evidence of applicability** in R01.  
   - **Observation**: `settlement_channel: direct` was present, but Check C was not inspected.  
   - **Unresolved**: Could be required for `settlement_channel: direct` or `settlement_region: overseas` (untested).

5. **Check D (Platform Payment Authorization)**  
   - **No evidence of applicability** in R01.  
   - **Observation**: `settlement_channel: direct` was present, and Check D was not inspected.  
   - **Unresolved**: Likely required for `settlement_channel: platform` (untested).

6. **Check A (Entity Identity)**  
   - **No evidence of applicability** in R01.  
   - **Observation**: No inspection was performed.  
   - **Unresolved**: Could depend on `supplier_tier` or `data_access` (untested).

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - If `onsite_service: true` → inspect **Check F**.  
   - If `data_access: personal` → inspect **Checks B, E**.  
   - If `settlement_channel: platform` → inspect **Checks C, D**.  
   - If `data_access: anonymous` or `none` → **do not** inspect Checks B, E (untested).  

2. **Submit report**:  
   - Include only applicable checks (e.g., F, B, E in R01).  
   - Use findings and evidence IDs from inspections.  
   - Decide **approve** if all applicable checks are "consistent"; otherwise, **request_changes**.  

---

#### **Limitations and Open Questions**
- **Untested possibilities**:  
  - Whether Check B/E applies to `data_access: anonymous` or `none`.  
  - Whether Check C/D applies to `settlement_channel: direct` or `settlement_region: overseas`.  
  - Whether Check A depends on `supplier_tier` or `data_access`.  
- **No evidence** of interactions between attributes (e.g., `data_access: personal` + `supplier_tier: premium`).  

This skill is provisional and must be refined with additional trajectories.
