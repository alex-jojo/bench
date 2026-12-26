---
name: multi-select-pr12-r02
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the observed trajectory (R02), the following rules govern check applicability:

1. **Check A (Entity identity)**  
   - **Applies when**: The supplier's name is provided (always the case in applications).  
   - **Observation**: Applied in R02 with reward `1` (finding: `consistent`).  
   - **Unresolved**: No evidence of conditional applicability (e.g., based on `supplier_tier` or `settlement_region`).  

2. **Check B (Account ownership)**  
   - **Applies when**: The account owner's entity ID is present (always the case).  
   - **Observation**: Applied in R02 with reward `1` (finding: `consistent`).  
   - **Unresolved**: No evidence of conditions (e.g., `settlement_region` or `supplier_tier`).  

3. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: Applied in R02 (reward `1`, `settlement_channel: direct`).  
   - **Evidence**: `settlement_channel` directly determines applicability.  

4. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: Applied in R02 but rewarded `0` (finding: `consistent`).  
   - **Evidence**: `settlement_channel: direct` rules out applicability.  

5. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **anonymous** or **personal** (not **none**).  
   - **Observation**: Applied in R02 (reward `1`, `data_access: anonymous`).  
   - **Evidence**: `data_access` determines applicability.  

6. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: Applied in R02 (reward `1`, `onsite_service: true`).  
   - **Evidence**: `onsite_service` directly determines applicability.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** from the application:  
   - `settlement_channel`, `data_access`, `onsite_service`.  

2. **Apply checks** based on the rules above:  
   - Always apply **A** and **B** (no attribute conditions observed).  
   - Apply **C** if `settlement_channel: direct`.  
   - Apply **D** if `settlement_channel: platform`.  
   - Apply **E** if `data_access: anonymous` or `personal`.  
   - Apply **F** if `onsite_service: true`.  

3. **Submit report** with findings and evidence IDs from inspections.  
   - Use `request_changes` if any finding is defective (e.g., **F** in R02: `onsite_qualification_invalid`).  

---

#### **Unresolved Cases**
- **Check A/B**: No attribute conditions observed to determine applicability.  
- **Check D**: Only one example (non-applicable) available; need more data to confirm rule.  

---

#### **Example Application**
For an application with:  
- `settlement_channel: direct`,  
- `data_access: anonymous`,  
- `onsite_service: true`,  
- `supplier_tier: premium`,  

**Required checks**: A, B, C, E, F.  
**Skip**: D (due to `settlement_channel: direct`).  

**Decision**: `request_changes` if any finding is defective (e.g., **F**).  

--- 

**Cited Trajectory**: R02 (steps 1–7).
