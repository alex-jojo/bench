---
name: multi-select-pr09-r11
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R11**

1. **Check A (Entity identity)**  
   - **Observation**: Applied (reward 1) in this case.  
   - **Public attributes**: `supplier_tier` is **premium**.  
   - **Hypothesis**: Check A is required when `supplier_tier` is **premium**.  
   - **Unresolved**: No other examples to confirm this rule.  

2. **Check B (Account ownership)**  
   - **Observation**: Applied (reward 1) in this case.  
   - **Public attributes**: `onsite_service` is **true**.  
   - **Hypothesis**: Check B is required when `onsite_service` is **true**.  
   - **Unresolved**: No other examples to confirm this rule.  

3. **Check C (Direct settlement documents)**  
   - **Observation**: Did not apply (reward 0).  
   - **Public attributes**: `settlement_channel` is **platform**.  
   - **Rule**: Check C is **required only when** `settlement_channel` is **direct**.  

4. **Check D (Platform payment authorization)**  
   - **Observation**: Did not apply (reward 0).  
   - **Public attributes**: `settlement_channel` is **platform**, `data_access` is **none**.  
   - **Hypothesis**: Check D is required when `settlement_channel` is **platform** **and** `data_access` is **not none**.  
   - **Unresolved**: No example where `data_access` is non-**none**.  

5. **Check E (Data processing terms)**  
   - **Observation**: Did not apply (reward 0).  
   - **Public attributes**: `data_access` is **none**.  
   - **Rule**: Check E is **required only when** `data_access` is **personal** or **anonymous**.  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Applied (reward 1).  
   - **Public attributes**: `onsite_service` is **true**.  
   - **Rule**: Check F is **required when** `onsite_service` is **true**.  

---

#### **Procedure for Applying Rules**

1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Check applicability** per rule:  
   - **Check A**: If `supplier_tier` is **premium**, inspect.  
   - **Check B**: If `onsite_service` is **true**, inspect.  
   - **Check C**: If `settlement_channel` is **direct**, inspect.  
   - **Check D**: If `settlement_channel` is **platform** and `data_access` is **personal** or **anonymous**, inspect.  
   - **Check E**: If `data_access` is **personal** or **anonymous**, inspect.  
   - **Check F**: If `onsite_service` is **true**, inspect.  

3. **Submit report** with:  
   - All applicable checks (with findings and evidence IDs from inspections).  
   - **Decision**: `approve` if all findings are **consistent**; `request_changes` if any finding is **defective**.  

---

#### **Unresolved Cases**  
- **Check A and B**: Rules are **hypothesized** but lack additional data to confirm.  
- **Check D**: No example with `data_access` ≠ **none** to validate the rule.  
- **Check E**: Confirmed rule (data_access ≠ **none**), but only one example.  

**Cite**: Trajectory R11, steps 1–6.
