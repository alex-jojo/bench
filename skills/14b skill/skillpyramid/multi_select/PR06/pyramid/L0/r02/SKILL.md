---
name: multi-select-pr06-r02
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory (R02)**

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Evidence**: In this case, `settlement_channel` was `"platform"` (not applicable), and the first inspection earned **reward 0**.  
   - **Unresolved**: No other examples confirm this rule yet.

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: In this case, `settlement_channel` was `"platform"` (applicable), and the first inspection earned **reward 1**.  
   - **Unresolved**: No counterexamples provided.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access != "none"`  
   - **Evidence**: Here, `data_access` was `"none"` (not applicable), and the first inspection earned **reward 0**.  
   - **Unresolved**: No other examples confirm this rule yet.

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Evidence**: In this case, `onsite_service` was `true` (applicable), and the first inspection earned **reward 1**.  
   - **Unresolved**: No counterexamples provided.

5. **Check A (Entity identity)**  
   - **Observation**: Applied in this case (`reward 1`), but **no attributes** (e.g., `supplier_tier == "premium"`) are confirmed to govern its applicability.  
   - **Unresolved**: Insufficient data to determine dependency.

6. **Check B (Account ownership)**  
   - **Observation**: Applied in this case (`reward 1`), but **no attributes** (e.g., `data_access == "none"`) are confirmed to govern its applicability.  
   - **Unresolved**: Insufficient data to determine dependency.

---

#### **Procedure for Applying Rules**

1. **Inspect checks based on attributes**:
   - **C**: Skip if `settlement_channel` is `"platform"`.
   - **D**: Inspect if `settlement_channel` is `"platform"`.
   - **E**: Skip if `data_access` is `"none"`.
   - **F**: Inspect if `onsite_service` is `true`.
   - **A & B**: Inspect unconditionally (no rule confirmed yet).

2. **Submit report**:
   - Include only checks with **reward 1** (applied) or **defective findings**.
   - Use `approve` if all applicable checks are consistent; `request_changes` if any finding is defective.

---

#### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed. Could depend on `supplier_tier`, but this requires further data.
- **Check B**: No attribute dependency confirmed. Could depend on `data_access` or other factors, but this requires further data.

#### **Citations**
- Trajectory R02, step 2 (Check E reward 0), step 3 (Check C reward 0), step 4 (Check D reward 1), step 5 (Check F reward 1), step 6 (Check B reward 1), step 1 (Check A reward 1).
