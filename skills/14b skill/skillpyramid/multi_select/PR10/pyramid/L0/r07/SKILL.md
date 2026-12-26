---
name: multi-select-pr10-r07
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R07**
This skill applies to the current instance and is based on the inspection of application **P1** with attributes:  
- `settlement_region`: domestic  
- `settlement_channel`: direct  
- `data_access`: personal  
- `onsite_service`: true  
- `supplier_tier`: premium  

---

#### **Confirmed Applicability Rules**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Evidence**: In R07, `settlement_channel` was direct, and the check was inspected with reward `1`.  
   - **Finding**: Consistent.  

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Evidence**: In R07, `data_access` was personal, and the check was inspected with reward `1`.  
   - **Finding**: Consistent.  

3. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Evidence**: In R07, `onsite_service` was true, and the check was inspected with reward `1`.  
   - **Finding**: Consistent.  

4. **Check A (Entity identity)**  
   - **Observation**: Inspected with reward `1` in R07.  
   - **Unresolved Condition**: No attribute directly links to this check. The check compares the applicant's name with the credential, but this does not depend on any of the five public attributes.  
   - **Possibility**: May be **always required** or tied to an unobserved condition (e.g., `supplier_tier`).  

---

#### **Untested Possibilities vs. Ruled-Out Cases**
- **Check B (Account ownership)**  
  - **Not inspected** in R07.  
  - **No evidence** rules it out, but the attributes do not include account owner entity IDs. Likely **not required** in this case.  

- **Check D (Platform payment authorization)**  
  - **Ruled out** in R07 because `settlement_channel` was **direct**, not **platform**.  
  - **Untested possibility**: Would apply if `settlement_channel` were **platform**.  

---

#### **Procedure for Future Applications**
1. **Inspect checks based on attributes**:  
   - **Check C** if `settlement_channel` is direct.  
   - **Check E** if `data_access` is personal.  
   - **Check F** if `onsite_service` is true.  
   - **Check A** if entity identity verification is explicitly required (unresolved condition).  

2. **Ignore checks** where attributes do not match known conditions (e.g., Check D for direct settlement).  

3. **Submit report** with findings and evidence IDs for applicable checks. If any finding is defective, use `request_changes`; otherwise, `approve`.  

---

#### **Unresolved Cases**
- **Check A**: No attribute dependency is confirmed. Requires further data to determine if it is always required or conditional.  
- **Check B**: No evidence of applicability in this instance. May depend on unobserved attributes (e.g., account ownership).  

**Cite**: Trajectory R07 (steps 1–5), observations with rewards `1` for checks A, C, E, F.
