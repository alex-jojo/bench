---
name: multi-select-pr12-r04
description: |
  Provisional Skill for Supplier Review Policy
---

### Provisional Skill for Supplier Review Policy

#### **Applicability Rules for Checks**
1. **Check C (Direct settlement documents)**  
   - **Required when**: `settlement_channel == "direct"`  
   - **Observation**: Applied in the recorded case (reward 1).  
   - **Rule**: Applicable if the payment channel is direct.  

2. **Check E (Data processing terms)**  
   - **Required when**: `data_access == "personal"`  
   - **Observation**: Applied in the recorded case (reward 1).  
   - **Rule**: Applicable if the supplier accesses personal data.  

3. **Check F (Onsite staff credentials)**  
   - **Required when**: `onsite_service == true`  
   - **Observation**: Not applied in the recorded case (reward 0).  
   - **Rule**: Inapplicable if the supplier provides off-site services.  

4. **Check D (Platform payment authorization)**  
   - **Required when**: `settlement_channel == "platform"`  
   - **Observation**: Not applied in the recorded case (reward 0).  
   - **Rule**: Inapplicable if the payment channel is direct.  

5. **Check B (Account ownership)**  
   - **Required when**: `supplier_tier == "premium"`  
   - **Observation**: Applied in the recorded case (reward 1).  
   - **Unresolved**: No evidence of inapplicability for non-premium tiers.  

6. **Check A (Entity identity)**  
   - **Status**: Applicability untested.  
   - **Observation**: Applied in the recorded case (reward 1).  
   - **Possibility**: May always apply, or depend on an unobserved attribute (e.g., `settlement_region` or `supplier_tier`).  

---

#### **Key Observations**
- **Confirmed Rules**:  
  - Checks **C**, **E**, and **F** are conditionally required based on `settlement_channel`, `data_access`, and `onsite_service`.  
  - Check **D** is excluded when `settlement_channel` is direct.  

- **Unresolved Cases**:  
  - Check **B**’s applicability may depend on `supplier_tier == "premium"`, but this is inferred from a single example.  
  - Check **A**’s rule remains untested; it could be always required or depend on an unobserved attribute.  

- **Ruled Out Possibilities**:  
  - Check **F** is not required for `onsite_service == false`.  
  - Check **D** is not required for `settlement_channel == "direct"`.  

---

#### **Procedure for New Applications**
1. **Inspect Checks Based on Attributes**:  
   - Use `settlement_channel`, `data_access`, and `onsite_service` to determine applicability for checks **C**, **E**, **F**, and **D**.  
   - Check **B** applies if `supplier_tier == "premium"` (tentative rule).  
   - Check **A** is always required (unconfirmed but observed in this case).  

2. **Submit Report**:  
   - Include only applicable checks with findings and evidence IDs.  
   - Use `request_changes` if any defective finding is detected (e.g., mismatch in check **B**).  

3. **Handle Edge Cases**:  
   - If `supplier_tier` is not "premium," re-evaluate check **B**’s applicability.  
   - If `settlement_channel` is neither "direct" nor "platform," re-evaluate checks **C** and **D**.  

---

#### **Citations**
- **Trajectory R04**:  
  - Check **C** applied (`settlement_channel == "direct"`), reward 1 (step 2).  
  - Check **E** applied (`data_access == "personal"`), reward 1 (step 3).  
  - Check **F** inapplicable (`onsite_service == false`), reward 0 (step 5).  
  - Check **D** inapplicable (`settlement_channel == "direct"`), reward 0 (step 6).  
  - Check **B** applied (`supplier_tier == "premium"`), reward 1 (step 1).  

This skill is provisional and must be validated with additional data for checks **A** and **B**.
