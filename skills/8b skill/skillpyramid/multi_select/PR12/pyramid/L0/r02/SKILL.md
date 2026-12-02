---
name: multi-select-pr12-r02
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules**
1. **Check A (Entity identity)**  
   - **Rule**: Always applicable.  
   - **Observation**: In trajectory R02 (step 6), the check was inspected and rewarded (reward 1) regardless of attributes. No evidence of dependency on attributes.  
   - **Unresolved**: May depend on attributes not recorded in this case (e.g., credential type).  

2. **Check B (Account ownership)**  
   - **Rule**: Always applicable.  
   - **Observation**: In R02 (step 1), the check was inspected and rewarded (reward 1). The facts showed consistent entity IDs, but no explicit attribute dependency.  
   - **Unresolved**: Could depend on attributes like `supplier_tier` or `settlement_region` not observed here.  

3. **Check C (Direct settlement documents)**  
   - **Rule**: Applicable if `settlement_channel` is **direct**.  
   - **Observation**: In R02 (step 5), the check was inspected and rewarded (reward 1) because `settlement_channel` was direct.  
   - **Ruled Out**: Not applicable if `settlement_channel` is platform (e.g., check D).  

4. **Check D (Platform payment authorization)**  
   - **Rule**: Applicable if `settlement_channel` is **platform**.  
   - **Observation**: In R02 (step 4), the check was inspected but not rewarded (reward 0) because `settlement_channel` was direct.  
   - **Unresolved**: Could depend on `settlement_region` (e.g., overseas vs. domestic).  

5. **Check E (Data processing terms)**  
   - **Rule**: Applicable if `data_access` is **anonymous** or **personal**.  
   - **Observation**: In R02 (step 2), the check was inspected and rewarded (reward 1) because `data_access` was anonymous.  
   - **Unresolved**: May require additional attributes like `supplier_tier` for stricter conditions.  

6. **Check F (Onsite staff credentials)**  
   - **Rule**: Applicable if `onsite_service` is **true**.  
   - **Observation**: In R02 (step 3), the check was inspected and rewarded (reward 1) because `onsite_service` was true.  
   - **Ruled Out**: Not applicable if `onsite_service` is false.  

---

#### **Key Distinctions**
- **Ruled Out**:  
  - Check D is **not applicable** if `settlement_channel` is direct (R02, step 4, reward 0).  
  - Check C is **not applicable** if `settlement_channel` is platform (implied by D’s rule).  

- **Unresolved**:  
  - Checks A and B may depend on attributes not observed in R02 (e.g., `supplier_tier`, `settlement_region`).  
  - Check E’s dependency on `supplier_tier` remains untested.  

---

#### **Procedure for New Applications**
1. **Inspect Checks Based on Attributes**:  
   - Use `settlement_channel` to determine C (direct) or D (platform).  
   - Use `onsite_service` to determine F.  
   - Use `data_access` to determine E (anonymous/personal).  
   - Always inspect A and B, as they are unconditionally applicable.  

2. **Submit Report**:  
   - Include only applicable checks with findings and evidence IDs from inspections.  
   - Use `request_changes` if any check has a defective finding (e.g., F’s invalid qualification).  

3. **Handle Unresolved Cases**:  
   - If attributes like `supplier_tier` or `settlement_region` are present, re-evaluate checks A, B, or E.  

---

#### **Citations**
- **Trajectory R02**:  
  - Check C (step 5, reward 1) and D (step 4, reward 0) confirm dependency on `settlement_channel`.  
  - Check F (step 3, reward 1) confirms dependency on `onsite_service`.  
  - Check E (step 2, reward 1) confirms dependency on `data_access`.  

This skill is provisional and requires further testing to resolve unresolved dependencies.
