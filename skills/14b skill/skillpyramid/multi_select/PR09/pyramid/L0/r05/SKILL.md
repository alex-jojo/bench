---
name: multi-select-pr09-r05
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R05)**
1. **Check A (Entity identity)**  
   - **Applicable when**: `supplier_tier` is **premium**.  
   - **Observation**: In R05, `supplier_tier` was "premium," and Check A was inspected with a reward of 1. No other attributes (e.g., `data_access`, `onsite_service`) directly correlate here.  
   - **Unresolved**: No evidence for other tiers (e.g., standard). A single example cannot confirm this rule.

2. **Check B (Account ownership)**  
   - **Applicable when**: `settlement_channel` is **platform**.  
   - **Observation**: In R05, `settlement_channel` was "platform," and Check B was inspected with a reward of 1.  
   - **Unresolved**: No data on other channels (e.g., direct). Cannot confirm this is a strict condition.

3. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Observation**: In R05, `onsite_service` was true, and Check F was inspected with a reward of 1.  
   - **Unresolved**: No evidence for `onsite_service` = false. Cannot rule out other conditions.

4. **Checks C, D, E**  
   - **No observations**: None of these checks were inspected in R05. Cannot infer applicability rules.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - If `supplier_tier` = **premium**, inspect **Check A**.  
   - If `settlement_channel` = **platform**, inspect **Check B**.  
   - If `onsite_service` = **true**, inspect **Check F**.  

2. **Submit report**:  
   - Include only applicable checks (A, B, F in R05).  
   - Use findings and evidence IDs from inspections.  
   - If all findings are "consistent," decide **approve**.  

---

#### **Unresolved Cases**
- **Check A**: No data for `supplier_tier` = standard.  
- **Check B**: No data for `settlement_channel` = direct.  
- **Checks C, D, E**: No observations in R05.  
- **Interactions**: No evidence of combined attribute conditions (e.g., `settlement_region` + `data_access`).  

**Caveat**: These rules are provisional and derived from a single trajectory. Additional data is needed to confirm or refine them.
