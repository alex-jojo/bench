---
name: multi-select-pr01-r18
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules**
Each check is evaluated based on the public attributes of the application. The following conditions are inferred from the observed trajectory **R18**:

1. **Check A: Entity identity**  
   - **Required always**.  
   - **Observation**: Applied in the example (`reward=1`), with no explicit attribute dependency.  
   - **Unresolved**: No evidence of conditional applicability.  

2. **Check B: Account ownership**  
   - **Required always**.  
   - **Observation**: Applied in the example (`reward=1`), with no explicit attribute dependency.  
   - **Unresolved**: No evidence of conditional applicability.  

3. **Check C: Direct settlement documents**  
   - **Required when `settlement_channel` is `direct`**.  
   - **Observation**: Not required in the example (`reward=0`), as `settlement_channel=platform`.  

4. **Check D: Platform payment authorization**  
   - **Required when `settlement_channel` is `platform`**.  
   - **Observation**: Applied in the example (`reward=1`), with `settlement_channel=platform`.  

5. **Check E: Data processing terms**  
   - **Required when `data_access` is `personal` or `anonymous`**.  
   - **Observation**: Applied in the example (`reward=1`), with `data_access=personal`.  

6. **Check F: Onsite staff credentials**  
   - **Required when `onsite_service` is `true`**.  
   - **Observation**: Applied in the example (`reward=1`), with `onsite_service=true`.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
2. **Apply checks** based on the above rules:  
   - Always inspect **A** and **B**.  
   - Inspect **C** if `settlement_channel=direct`.  
   - Inspect **D** if `settlement_channel=platform`.  
   - Inspect **E** if `data_access=personal` or `anonymous`.  
   - Inspect **F** if `onsite_service=true`.  
3. **Collect findings** and `evidence_id` from each inspection.  
4. **Submit report**:  
   - If any check returns a **defective finding** (e.g., `account_owner_mismatch`), set `decision=request_changes`.  
   - Otherwise, set `decision=approve`.  

---

#### **Unresolved Cases**
- **Check A and B**: No attributes were observed to influence applicability. A single example cannot confirm "always required" status.  
- **Check E**: Only tested with `data_access=personal`. Not confirmed for `anonymous`.  

---

#### **Example Application**
For the application in **R18**:  
- **Checks A, B, D, E, F** are required (based on attributes).  
- **Check C** is not required (`settlement_channel=platform`).  
- **Report includes findings** for all applicable checks, with `decision=request_changes` due to `account_owner_mismatch` in **Check B**.  

**Cited Evidence**:  
- **Check C**: Step 2, `reward=0` when `settlement_channel=platform`.  
- **Check D**: Step 1, `reward=1` when `settlement_channel=platform`.  
- **Check F**: Step 6, `reward=1` when `onsite_service=true`.  

**Note**: This skill is provisional. Further data is needed to confirm "always/never" rules for **A**, **B**, and **E**.
