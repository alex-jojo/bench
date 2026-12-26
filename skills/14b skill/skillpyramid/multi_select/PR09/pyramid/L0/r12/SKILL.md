---
name: multi-select-pr09-r12
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R12)**

1. **Check A: Entity identity**  
   - **Observation**: Applied (reward 1) when `data_access` is **personal**.  
   - **Established**: Likely required when `data_access` is **personal**.  
   - **Unresolved**: No evidence for other conditions (e.g., `data_access` = anonymous or none).  

2. **Check B: Account ownership**  
   - **Observation**: Applied (reward 1) when `supplier_tier` is **standard** and `onsite_service` is **true**.  
   - **Established**: Possibly required when **both** `supplier_tier` = standard **and** `onsite_service` = true.  
   - **Unresolved**: No evidence for other combinations (e.g., `supplier_tier` = premium or `onsite_service` = false).  

3. **Check C: Direct settlement documents**  
   - **Observation**: Did **not** apply (reward 0) when `settlement_channel` is **direct** and `data_access` is **personal**.  
   - **Established**: Likely **not** required when `settlement_channel` = direct **and** `data_access` = personal.  
   - **Unresolved**: Could be required if `settlement_channel` = direct **and** `data_access` ≠ personal (not tested).  

4. **Check D: Platform payment authorization**  
   - **Observation**: Did **not** apply (reward 0) when `settlement_channel` is **direct**.  
   - **Established**: Likely required only when `settlement_channel` = **platform**.  
   - **Unresolved**: No evidence for `settlement_channel` = direct (tested here) or other scenarios.  

5. **Check E: Data processing terms**  
   - **Observation**: Applied (reward 1) when `data_access` is **personal**.  
   - **Established**: Required when `data_access` = **personal**.  
   - **Unresolved**: No evidence for `data_access` = anonymous or none.  

6. **Check F: Onsite staff credentials**  
   - **Observation**: Applied (reward 1) when `onsite_service` is **true**.  
   - **Established**: Required when `onsite_service` = **true**.  
   - **Unresolved**: No evidence for `onsite_service` = false.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** using the rules above.  
   - Example: If `data_access` = personal, apply **A** and **E**.  
   - If `onsite_service` = true, apply **F**.  
   - If `supplier_tier` = standard and `onsite_service` = true, apply **B**.  
   - If `settlement_channel` = platform, apply **D**.  

3. **Inspect each selected check** using `inspect(application_id, check_id)`.  
4. **Compile findings** and **evidence IDs** from successful inspections.  
5. **Submit report** with:  
   - All applicable checks (with findings and evidence IDs).  
   - **Decision**: `approve` if all findings are consistent; `request_changes` if any finding is defective.  

---

#### **Key Notes**
- **Single example limits**: Rules are provisional and may require further validation.  
- **Untested possibilities**:  
  - Check C may apply if `settlement_channel` = direct **and** `data_access` ≠ personal.  
  - Check B may apply under other `supplier_tier`/`onsite_service` combinations.  
- **No assumptions**: Do not infer rules from check names (e.g., "platform" in Check D does not imply it is required for `settlement_channel` = platform).  

--- 

**Cited Trajectory**: R12 (steps 1–7).  
**Unresolved Cases**: All rules depend on at most two attributes but require more data to confirm.
