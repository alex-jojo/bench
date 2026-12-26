---
name: multi-select-pr04-r07
description: |
  Provisional Skill: Supplier Application Review Policy (Based on Trajectory R07)
---

### Provisional Skill: Supplier Application Review Policy (Based on Trajectory R07)

#### **Applicability Rules (Observed Conditions)**

1. **Check A (Entity identity)**  
   - **Observed**: Applied when `supplier_name` matches `credential_name`.  
   - **Attributes**: No explicit dependency on public attributes (only entity name match).  
   - **Unresolved**: No evidence of attribute dependency. May be universally required or conditional on `supplier_tier` (premium in this case).  

2. **Check B (Account ownership)**  
   - **Observed**: Applied when `applicant_entity_id` matches `account_owner_entity_id`.  
   - **Attributes**: No explicit dependency on public attributes (only entity ID match).  
   - **Unresolved**: No evidence of attribute dependency. May be universally required or conditional on `data_access` (anonymous in this case).  

3. **Check C (Direct settlement documents)**  
   - **Unobserved**: Not inspected in this trajectory.  
   - **Unresolved**: Cannot determine conditions. Likely tied to `settlement_region` or `settlement_channel`, but no evidence.  

4. **Check D (Platform payment authorization)**  
   - **Observed**: Applied when `settlement_channel` is `platform`.  
   - **Attributes**: **Definite dependency**: `settlement_channel == "platform"`.  
   - **Evidence**: Reward = 1 in this case. No conflicting examples.  

5. **Check E (Data processing terms)**  
   - **Observed**: Applied when `data_access` is `anonymous` and terms are present.  
   - **Attributes**: **Likely dependency**: `data_access != "none"`.  
   - **Unresolved**: No evidence for `data_access == "personal"` or other tiers.  

6. **Check F (Onsite staff credentials)**  
   - **Unobserved**: Not inspected in this trajectory.  
   - **Unresolved**: Likely tied to `onsite_service == true`, but no evidence.  

---

#### **Procedure for Applying Rules**
1. **Determine applicable checks**:  
   [reuse skill: determine-check-applicability-based-on-attributes | when: before inspecting checks | provides: list of check IDs to inspect]  

2. **Inspect checks**:  
   - For each check in the determined list, use the `inspect` tool to verify applicability.  
   - Collect findings and evidence IDs from each inspection.  

3. **Submit report**:  
   - Include only checks with observed applicability (e.g., D, E, A, B in this case).  
   - Use findings and evidence IDs from inspections.  
   - **Decision**: `approve` if all applicable checks are "consistent"; otherwise, `request_changes`.  

---

#### **Unresolved Cases**
- **Check C and F**: No evidence of applicability conditions.  
- **Check A/B**: No attribute-based rules confirmed; may be universally required.  
- **Check E**: Hypothesized dependency on `data_access != "none"` needs confirmation.  

**Cite**: Trajectory R07, steps 1–5 (checks A, B, D, E). No other trajectories provided.
