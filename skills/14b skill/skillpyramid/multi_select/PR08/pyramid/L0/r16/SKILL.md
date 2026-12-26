---
name: multi-select-pr08-r16
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
1. **Check C (Direct settlement documents)** applies **only when** `settlement_channel` is **direct**.  
   - *Evidence*: In trajectory R16, `settlement_channel` was **platform**, and the first inspection of C returned **reward 0** (inapplicable).  
   - *Unresolved*: No other examples confirm if `settlement_channel = direct` triggers C.  

2. **Check D (Platform payment authorization)** applies **only when** `settlement_channel` is **platform**.  
   - *Evidence*: In trajectory R16, `settlement_channel` was **platform**, and the first inspection of D returned **reward 1** (applicable).  
   - *Unresolved*: No other examples confirm this rule.  

3. **Check E (Data processing terms)** applies **only when** `data_access` is **personal**.  
   - *Evidence*: In trajectory R16, `data_access` was **personal**, and the first inspection of E returned **reward 1** (applicable).  
   - *Unresolved*: No other examples confirm this rule.  

4. **Check F (Onsite staff credentials)** may apply **when** `onsite_service` is **true**, but this is **unresolved**.  
   - *Evidence*: In trajectory R16, `onsite_service` was **true**, but F was **uninspected**.  
   - *Unresolved*: No direct evidence confirms or rules out F’s applicability in this condition.  

5. **Check A (Entity identity)** and **Check B (Account ownership)** have **unresolved applicability conditions**.  
   - *Observations*:  
     - A was **applicable** (reward 1) in R16, but no attributes directly link to its condition.  
     - B was **applicable** (reward 1) in R16, but `account_owner_entity_id` is not a public attribute.  
   - *Unresolved*: No clear dependency on public attributes.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes**:  
   - Use **C** if `settlement_channel = direct`.  
   - Use **D** if `settlement_channel = platform`.  
   - Use **E** if `data_access = personal`.  
   - Use **F** if `onsite_service = true` (tentative).  
   - **A and B** are **unresolved**; inspect only if forced by other evidence or policy.  

2. **Submit report**:  
   - Include **only applicable checks** (e.g., C, D, E in R16).  
   - Use findings and evidence IDs from inspections.  
   - Decide **approve** if all applicable checks are **consistent**; otherwise, **request_changes**.  

---

#### **Key Limitations**
- **Unresolved dependencies**: A, B, and F lack sufficient evidence to define clear rules.  
- **No evidence for "never" rules**: A single example (e.g., C’s reward 0) does not rule out applicability in other contexts.  
- **No data on multi-attribute checks**: No examples confirm rules based on combinations of attributes (e.g., `data_access` + `onsite_service`).  

**Cite**: Trajectory R16 (steps 2, 4, 5 for C, D, E; step 1 for B; step 3 for A).
