---
name: multi-select-pr03-r07
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check A (Entity identity)**  
   - **Applicable when**: Supplier tier is *premium* (observed in this case).  
   - **Evidence**: Reward of `1` on first inspection.  
   - **Unresolved**: No other examples to confirm if this is a universal rule for premium tiers.  

2. **Check B (Account ownership)**  
   - **Applicable when**: Data access is *anonymous* (observed in this case).  
   - **Evidence**: Reward of `1` on first inspection.  
   - **Unresolved**: No other examples to confirm if this is a universal rule for anonymous data access.  

3. **Check E (Data processing terms)**  
   - **Applicable when**: Data access is *anonymous* (observed in this case).  
   - **Evidence**: Reward of `1` on first inspection.  
   - **Unresolved**: No other examples to confirm if this is a universal rule for anonymous data access.  

4. **Check F (Onsite staff credentials)**  
   - **Applicable when**: Onsite service is *true* (observed in this case).  
   - **Evidence**: Reward of `1` on first inspection.  
   - **Rule**: Directly tied to `onsite_service = true`.  

#### **Unresolved Cases**
- **Check C (Direct settlement documents)**:  
  - **Possibility**: May depend on `settlement_region` (domestic) and `settlement_channel` (platform).  
  - **Evidence**: Not inspected in this case.  
  - **Rule**: Unconfirmed; requires further data.  

- **Check D (Platform payment authorization)**:  
  - **Possibility**: May depend on `settlement_channel` (platform).  
  - **Evidence**: Not inspected in this case.  
  - **Rule**: Unconfirmed; requires further data.  

#### **Procedure for Future Applications**
1. **Inspect applicable checks** based on the following rules:  
   - **Check A**: If `supplier_tier = premium`.  
   - **Check B**: If `data_access = anonymous`.  
   - **Check E**: If `data_access = anonymous`.  
   - **Check F**: If `onsite_service = true`.  
2. **Submit findings** for all applicable checks, including evidence IDs from inspections.  
3. **Decision**: Use `request_changes` if any findings are defective (e.g., mismatch in Check B).  

#### **Citations**
- **Trajectory R07**:  
  - Step 1 (Check F): `onsite_service = true` → applicable.  
  - Step 2 (Check A): `supplier_tier = premium` → applicable.  
  - Step 3 (Check E): `data_access = anonymous` → applicable.  
  - Step 4 (Check B): `data_access = anonymous` → applicable.  

#### **Notes**
- A single example cannot establish universal rules (e.g., Check A may apply only to premium tiers).  
- Uninspected checks (C, D) require further analysis.  
- The policy is fixed but not fully characterized by this single case.
