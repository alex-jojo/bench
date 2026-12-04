---
name: multi-select-pr05-r16
description: |
  Provisional Skill for Supplier Review Policy
---

### Provisional Skill for Supplier Review Policy

#### Applicability Rules (Based on Trajectory R16, Application P1)
1. **Check A (Entity identity)**  
   - **Observation**: Applied (reward=1) when applicant name matched credential.  
   - **Unresolved**: No clear attribute dependency (e.g., `supplier_tier` or `settlement_region`). Requires more data to confirm if always required or conditional.

2. **Check B (Account ownership)**  
   - **Observation**: Applied (reward=1) with matching entity IDs.  
   - **Unresolved**: No attribute dependency identified (e.g., `data_access` or `supplier_tier`). Could be always required or conditional on untested attributes.

3. **Check C (Direct settlement documents)**  
   - **Observation**: Inapplicable (reward=0) when `settlement_channel` is **platform**.  
   - **Rule**: Applies **only if** `settlement_channel` is **direct**.  
   - **Untested**: Whether it applies when `settlement_channel` is **direct** (requires new data).

4. **Check D (Platform payment authorization)**  
   - **Observation**: Applied (reward=1) when `settlement_channel` is **platform**.  
   - **Rule**: Applies **only if** `settlement_channel` is **platform**.  
   - **Untested**: Whether it applies when `settlement_channel` is **direct** (requires new data).

5. **Check E (Data processing terms)**  
   - **Observation**: Inapplicable (reward=0) when `data_access` is **none**.  
   - **Rule**: Applies **only if** `data_access` is **anonymous** or **personal**.  
   - **Untested**: Whether it applies when `data_access` is **anonymous** or **personal** (requires new data).

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Applied (reward=1) when `onsite_service` is **true**.  
   - **Rule**: Applies **only if** `onsite_service` is **true**.  
   - **Untested**: Whether it applies when `onsite_service` is **false** (requires new data).

---

#### Procedure for Applying Rules
1. **Identify Application Attributes**:  
   - Use `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.

2. **Select Applicable Checks**:  
   - **Check C**: Only if `settlement_channel` is **direct**.  
   - **Check D**: Only if `settlement_channel` is **platform**.  
   - **Check E**: Only if `data_access` is **anonymous** or **personal**.  
   - **Check F**: Only if `onsite_service` is **true**.  
   - **Check A & B**: Unresolved; inspect if no attribute rules are confirmed.

3. **Submit Report**:  
   - Include only applicable checks with their `finding` and `evidence_id`.  
   - Use `approve` if all findings are **consistent**; otherwise, use `request_changes`.

---

#### Key Constraints
- **Evidence-Ruled-Out Cases**:  
  - Check C does **not** apply when `settlement_channel` is **platform** (Trajectory R16, Step 5).  
  - Check E does **not** apply when `data_access` is **none** (Trajectory R16, Step 3).  

- **Untested Possibilities**:  
  - Check C may apply if `settlement_channel` is **direct**.  
  - Check E may apply if `data_access` is **anonymous** or **personal**.  
  - Check A and B require further data to determine dependency on attributes.  

- **No Always/Never Rules**:  
  Single examples cannot establish universal rules (e.g., Check A/B). Alternative explanations must be preserved.  

--- 

**Note**: This skill is provisional and must be validated with additional trajectories.
