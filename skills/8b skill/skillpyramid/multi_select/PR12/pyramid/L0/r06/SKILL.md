---
name: multi-select-pr12-r06
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Established Applicability Rules**
1. **Check C (Direct settlement documents)**  
   - **Rule**: Applicable **only if** `settlement_channel` is **direct**.  
   - **Evidence**: In trajectory R06, `settlement_channel` was **platform**, and the first inspection of check C returned a reward of **0**, indicating inapplicability. This confirms the rule that check C is **not applicable** when settlement is via a platform.  

2. **Check B (Account ownership)**  
   - **Rule**: Applicable **always** (no attribute dependency identified).  
   - **Evidence**: In trajectory R06, check B was inspected and rewarded **1**, indicating applicability. No attribute conflicts or dependencies were observed in this case.  

3. **Check A (Entity identity)**  
   - **Rule**: Applicable **if** `supplier_tier` is **standard** (tentative).  
   - **Evidence**: In trajectory R06, `supplier_tier` was **standard**, and check A was applicable (reward **1**). However, this is **not confirmed** as a universal rule without further data.  

#### **Unresolved Applicability Rules**
4. **Check E (Data processing terms)**  
   - **Possibility**: May depend on `data_access` (e.g., applicable if `data_access` is **personal** or **anonymous**).  
   - **Evidence**: No observations in R06.  

5. **Check D (Platform payment authorization)**  
   - **Possibility**: May depend on `settlement_channel` (e.g., applicable if `settlement_channel` is **platform**).  
   - **Evidence**: No observations in R06.  

6. **Check F (Onsite staff credentials)**  
   - **Possibility**: May depend on `onsite_service` (e.g., applicable if `onsite_service` is **true**).  
   - **Evidence**: No observations in R06.  

#### **Key Distinctions**
- **Ruled Out**: Check C is **not applicable** for `settlement_channel: platform`.  
- **Untested**: Rules for checks A, D, E, and F remain unresolved.  

#### **Procedure for Applying Rules**
1. **Check Applicability**:  
   - Use the rules for checks B and C.  
   - For other checks (A, D, E, F), inspect based on observed attributes (e.g., `supplier_tier`, `settlement_channel`, `onsite_service`).  
2. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any applicable finding is defective (e.g., check A’s identity mismatch in R06).  

#### **Citations**
- **Check C Rule**: Trajectory R06, step 1 (reward 0 for `settlement_channel: platform`).  
- **Check B Rule**: Trajectory R06, step 2 (reward 1).  
- **Check A Rule**: Trajectory R06, step 3 (reward 1 for `supplier_tier: standard`).  

This skill preserves alternative explanations for unresolved checks and distinguishes tested rules from untested possibilities.
