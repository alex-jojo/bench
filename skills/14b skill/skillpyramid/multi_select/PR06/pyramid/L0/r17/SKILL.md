---
name: multi-select-pr06-r17
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Single Trajectory)**

1. **Check A (Entity identity)**  
   - **Observation**: Applicable (reward=1) in this case.  
   - **Condition**: No clear public attribute dependency. Supplier name matched credential name (material fact), but public attributes do not include names.  
   - **Unresolved**: Cannot confirm dependency on public attributes. May require further data.

2. **Check B (Account ownership)**  
   - **Observation**: Applicable (reward=1).  
   - **Condition**: Likely tied to `data_access = personal` (as in this case).  
   - **Unresolved**: No other examples to confirm this link.

3. **Check C (Direct settlement documents)**  
   - **Observation**: Applicable (reward=1).  
   - **Condition**: **Settlement_channel = direct** (as in this case).  
   - **Established**: Confirmed by trajectory.

4. **Check D (Platform payment authorization)**  
   - **Observation**: Inapplicable (reward=0).  
   - **Condition**: **Settlement_channel ≠ platform** (this case used `direct`).  
   - **Established**: Confirmed by trajectory.

5. **Check E (Data processing terms)**  
   - **Observation**: Applicable (reward=1).  
   - **Condition**: **Data_access = personal** (as in this case).  
   - **Established**: Confirmed by trajectory.

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Inapplicable (reward=0).  
   - **Condition**: **Onsite_service = false** (as in this case).  
   - **Established**: Confirmed by trajectory.

---

#### **Procedure for Applying Rules**
1. **Identify public attributes** of the current application.  
2. **Apply rules** to determine applicable checks:  
   - **Check C**: If `settlement_channel = direct`, inspect.  
   - **Check D**: If `settlement_channel = platform`, inspect.  
   - **Check E**: If `data_access = personal`, inspect.  
   - **Check F**: If `onsite_service = true`, inspect.  
   - **Check B**: If `data_access = personal`, inspect (provisional).  
   - **Check A**: Always inspect (provisional; requires validation).  
3. **Inspect** each applicable check using `inspect(application_id, check_id)`.  
4. **Compile findings** and submit a report with `submit_report(application_id, report)`, including only applicable checks.  
5. **Decision**: Approve if all applicable checks are consistent; otherwise, request changes.

---

#### **Unresolved Cases**
- **Check A**: No public attribute dependency confirmed.  
- **Check B**: Dependency on `data_access = personal` is provisional.  
- **Check F**: Only one example (false `onsite_service`) confirms inapplicability.  

#### **Citations**
- Trajectory `R17` (step 1–6): Observations for checks A–F and their rewards.  
- Reward semantics: First valid inspection reward=1 indicates applicability.  

This skill is provisional and requires further data to confirm dependencies for checks A and B.
