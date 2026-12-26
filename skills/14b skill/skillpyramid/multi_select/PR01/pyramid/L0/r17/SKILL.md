---
name: multi-select-pr01-r17
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R17)**

1. **Check A (Entity identity)**  
   - **Applies when**: `settlement_region` is **domestic**.  
   - **Observation**: In this case, `settlement_region` was "domestic," and the check was applicable (reward 1).  
   - **Unresolved**: No other data points to confirm if this rule holds universally or if other attributes (e.g., `supplier_tier`) might also influence this check.

2. **Check B (Account ownership)**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Observation**: The application had `supplier_tier` as "premium," and the check was applicable (reward 1).  
   - **Unresolved**: No evidence for standard-tier applications. Could be required for all tiers or only premium.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: `data_access` was "personal," and the check was applicable (reward 1).  
   - **Unresolved**: No data on whether this check is required for "anonymous" or "none" access levels.

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: `onsite_service` was true, and the check was applicable (reward 1).  
   - **Unresolved**: No data on whether this check applies when `onsite_service` is false.

5. **Check C (Direct settlement documents)**  
   - **Untested**: Not inspected in this trajectory.  
   - **Unresolved**: No evidence to determine applicability conditions.

6. **Check D (Platform payment authorization)**  
   - **Untested**: Not inspected in this trajectory.  
   - **Unresolved**: No evidence to determine applicability conditions.

---

#### **Key Inferences**
- **Supported Rules**:  
  - `onsite_service` → Check F.  
  - `data_access` = "personal" → Check E.  
  - `settlement_region` = "domestic" → Check A.  
  - `supplier_tier` = "premium" → Check B.  

- **Unresolved Cases**:  
  - No data on whether checks A/B/E/F are required for non-matching attribute values (e.g., `supplier_tier` = "standard," `data_access` = "anonymous").  
  - Checks C and D remain untested and unclassified.

---

#### **Procedure for Future Applications**
1. **Inspect checks based on public attributes**:  
   - If `onsite_service` is true → Inspect **F**.  
   - If `data_access` is "personal" → Inspect **E**.  
   - If `settlement_region` is "domestic" → Inspect **A**.  
   - If `supplier_tier` is "premium" → Inspect **B**.  

2. **Handle untested checks (C/D)**:  
   - No rule derived from this trajectory. Inspect only if additional context or policy updates suggest relevance.

3. **Submit report**:  
   - Include findings for applicable checks (e.g., F, E, A, B in this case).  
   - If any finding is defective (e.g., F’s `onsite_qualification_invalid`), set decision to **request_changes**.  

---

#### **Evidence Cited**
- Trajectory **R17**, steps 1–5:  
  - Check B (reward 1) with `supplier_tier` = "premium".  
  - Check E (reward 1) with `data_access` = "personal".  
  - Check F (reward 1) with `onsite_service` = true.  
  - Check A (reward 1) with `settlement_region` = "domestic".  

**Note**: These rules are provisional and require validation against additional trajectories.
