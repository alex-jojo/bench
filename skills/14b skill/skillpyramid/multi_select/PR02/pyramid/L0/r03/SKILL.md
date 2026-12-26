---
name: multi-select-pr02-r03
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules for Checks**
Based on the single observed trajectory (R03), the following provisional rules are inferred:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R03, `settlement_channel == "direct"` and the reward was **0**, indicating inapplicability. This suggests the check is required **only when** the settlement channel is **platform**.

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R03, `settlement_channel == "direct"` and the reward was **0**, aligning with the hypothesis that this check is required **only for platform** settlements.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access != "none"`  
   - **Observation**: In R03, `data_access == "none"` and the reward was **0**, implying inapplicability. This check likely applies **only when** the supplier has access to **anonymous** or **personal** data.

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R03, `onsite_service == false` and the reward was **0**, supporting the rule that this check is required **only when** onsite services are provided.

5. **Check A (Entity identity)**  
   - **Unresolved**: The reward was **1** in R03, but no clear attribute combination (e.g., `supplier_tier`, `settlement_region`) explains this. Requires further data to determine dependencies.

6. **Check B (Account ownership)**  
   - **Unresolved**: The reward was **1** in R03, but the attributes (`supplier_tier == "standard"`, `data_access == "none"`) do not clearly define its applicability. Further examples are needed.

---

#### **Procedure for Applying Rules**
1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Check applicability** for each rule:
   - **C & D**: If `settlement_channel == "platform"`, inspect both checks.
   - **E**: If `data_access != "none"`, inspect E.
   - **F**: If `onsite_service == true`, inspect F.
   - **A & B**: No rule inferred; inspect if additional evidence emerges (e.g., defects or other trajectories).

3. **Submit report**:
   - Include only checks with **reward 1** (applicable) or **defective findings**.
   - Use `request_changes` if any applicable check has a defective finding (e.g., inconsistent `finding`).

---

#### **Unresolved Cases**
- **Check A and B**: No attribute-based rule can be determined from R03. These checks may depend on combinations not observed here (e.g., `supplier_tier` or `settlement_region`), or they may be **always required** (contradicting the "at most two attributes" rule). Further data is needed.

---

#### **Cited Evidence**
- **Trajectory R03**:  
  - Steps 1–6 show rewards for checks (A: 1, B: 1, C: 0, D: 0, E: 0, F: 0).  
  - Attributes: `settlement_channel == "direct"`, `data_access == "none"`, `onsite_service == false`.
