---
name: multi-select-pr02-r19
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicability Rules (Based on Trajectory R19)

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R19, `settlement_channel` was **platform**, and the first inspection of C returned **reward 0** (inapplicable). This confirms that C is not required when `settlement_channel` is **platform**.  

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R19, `settlement_channel` was **platform**, and the first inspection of D returned **reward 1** (applicable). This confirms D is required when `settlement_channel` is **platform**.  

3. **Check A (Entity identity)**  
   - **Observation**: Inspected and returned **reward 1** (applicable) in R19.  
   - **Unresolved**: No attribute dependency is evident from this single example. Could be always required or tied to other attributes (e.g., `supplier_name` matching credential).  

4. **Check B (Account ownership)**  
   - **Observation**: Inspected and returned **reward 1** (applicable) in R19.  
   - **Unresolved**: No attribute dependency is evident. Could be always required or tied to attributes like `supplier_tier` (premium in R19).  

5. **Check E (Data processing terms)**  
   - **Observation**: Not inspected in R19.  
   - **Unresolved**: No evidence of applicability. May depend on `data_access` (e.g., required if `data_access` is **personal** or **anonymous**).  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Not inspected in R19.  
   - **Unresolved**: No evidence of applicability. May depend on `onsite_service` (e.g., required if `onsite_service` is **true**).  

---

#### Procedure for Applying Rules  
1. **Determine `settlement_channel`**:  
   - If **direct**, inspect **C**.  
   - If **platform**, inspect **D**.  

2. **Inspect A and B**:  
   - Both were applicable in R19. No attribute dependency observed; inspect both unless further data rules out their applicability.  

3. **Inspect E and F conditionally**:  
   - **E**: Only if `data_access` is **personal** or **anonymous**.  
   - **F**: Only if `onsite_service` is **true**.  

4. **Submit Report**:  
   - Include all applicable checks (e.g., A, B, D in R19).  
   - Use **approve** if all findings are **consistent**; **request_changes** if any finding is **defective**.  

---

#### Notes  
- **Untested possibilities**: A/B applicability may depend on other attributes (e.g., `supplier_tier`).  
- **Evidence ruled out**: C is not required when `settlement_channel` is **platform** (R19, step 1).  
- **Single example limitations**: Cannot confirm always/never rules for A, B, E, or F.  

Cite: Trajectory R19 (steps 1–5).
