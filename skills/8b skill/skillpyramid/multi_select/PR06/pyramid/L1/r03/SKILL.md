---
name: multi-select-pr06-r03
description: |
  Provisional Skill: Supplier Application Check Applicability Rules with Shared Checks
---

### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Derived from Observations**
1. **Check C (Direct settlement documents)**  
   - **Rule**: Applicable **only if** `settlement_channel` is `direct`.  
   - **Evidence**: In the recorded case, `settlement_channel` was `platform`, and the first inspection of Check C returned a reward of `0`, indicating inapplicability.  
   - **Untested Possibility**: Could this check depend on additional attributes (e.g., `data_access`)? No evidence is provided to confirm or refute this.

2. **Check D (Platform payment authorization)**  
   - **Rule**: Applicable **if** `settlement_channel` is `platform`.  
   - **Evidence**: In the recorded case, `settlement_channel` was `platform`, and the first inspection of Check D returned a reward of `1`, confirming applicability.  
   - **Untested Possibility**: Could this check depend on `settlement_region` (e.g., overseas vs. domestic)? No evidence is provided to confirm or refute this.

3. **Check F (Onsite staff credentials)**  
   - **Rule**: Applicable **only if** `onsite_service` is `true`.  
   - **Evidence**: In the recorded case, `onsite_service` was `false`, and the first inspection of Check F returned a reward of `0`, indicating inapplicability.  
   - **Untested Possibility**: Could this check depend on `supplier_tier` (e.g., premium vs. standard)? No evidence is provided to confirm or refute this.

4. **Check E (Data processing terms)**  
   - **Rule**: **Inapplicable** in the recorded case (reward `0`).  
   - **Evidence**: The first inspection of Check E returned a reward of `0`, but no explicit attribute dependency is observed.  
   - **Untested Possibility**: Could this check depend on `data_access` (e.g., anonymous vs. personal)? No evidence is provided to confirm or refute this.

---

#### **Key Observations**
- **Ruled Out**:  
  - Check C is **not applicable** when `settlement_channel` is `platform`.  
  - Check F is **not applicable** when `onsite_service` is `false`.  
- **Unresolved**:  
  - Check A (Entity identity) and Check B (Account ownership) are now delegated to a shared skill (see reuse reference below).  
  - Check E’s applicability conditions remain undetermined due to insufficient data.  

#### **Procedure for New Applications**
1. **Determine Applicability**:  
   - Use the above rules to select checks based on the application’s attributes.  
   - For unresolved checks (e.g., E), inspect them regardless of attributes to confirm applicability.  
2. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., Check A’s mismatch).  
   - Complete all applicable checks even after defects are found.  

#### **Citations**
- Trajectory R03, Step 1–7: Observations for Check C (reward 0), D (reward 1), F (reward 0), A (reward 1), B (reward 1).  
- Policy: Each check depends on **at most two attributes**, independent of IDs or material quality.  

#### **Workflow Updates**
[reuse skill: check-a-entity-identity | when: always | provides: entity and ownership verification]  
1. Perform entity identity (Check A) and account ownership (Check B) verification via the shared skill.  
2. Proceed with attribute-dependent checks (C, D, E, F) based on application attributes.
