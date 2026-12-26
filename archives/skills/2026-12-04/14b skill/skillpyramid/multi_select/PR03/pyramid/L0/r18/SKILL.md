---
name: multi-select-pr03-r18
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Inferred from Trajectory R18)**

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R18, `settlement_channel` was "direct", and the check was applicable (reward 1).  
   - **Untested Possibility**: If `settlement_channel` is "platform", this check may not apply.  

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R18, `settlement_channel` was "direct", and the check was inapplicable (reward 0).  
   - **Untested Possibility**: If `settlement_channel` is "platform", this check may apply.  

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal** or **anonymous** (i.e., not "none").  
   - **Observation**: In R18, `data_access` was "anonymous", and the check was applicable (reward 1).  
   - **Untested Possibility**: If `data_access` is "none", this check may not apply.  

4. **Check A (Entity identity)**  
   - **Observation**: Applicable (reward 1) in R18.  
   - **Unclear Dependency**: No clear attribute link (e.g., `supplier_name` vs. `credential_name` is not a public attribute).  
   - **Untested Possibility**: May always apply or depend on other attributes not observed here.  

5. **Check B (Account ownership)**  
   - **Observation**: Applicable (reward 1) in R18.  
   - **Unclear Dependency**: No clear attribute link (e.g., `applicant_entity_id` vs. `account_owner_entity_id` is not a public attribute).  
   - **Untested Possibility**: May always apply or depend on other attributes not observed here.  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Not inspected in R18.  
   - **Untested Possibility**: May apply when `onsite_service` is **true** (since the check verifies onsite staff credentials).  

---

#### **Procedure for Applying Rules and Submitting Reports**

1. **Identify Public Attributes**:  
   - Use `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  

2. **Determine Applicable Checks**:  
   - **Check C**: If `settlement_channel` is "direct", inspect it.  
   - **Check D**: If `settlement_channel` is "platform", inspect it.  
   - **Check E**: If `data_access` is "personal" or "anonymous", inspect it.  
   - **Check A/B**: Inspect if no other rules exclude them (requires further data).  
   - **Check F**: If `onsite_service` is "true", inspect it.  

3. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `approve` if all applicable checks are "consistent"; otherwise, use `request_changes`.  

---

#### **Unresolved Cases**  
- **Check A/B**: No clear dependency on public attributes.  
- **Check F**: No evidence from this trajectory.  
- **Check E**: Hypothesized dependency on `data_access` (needs confirmation).  

**Cite**: Trajectory R18 (steps 1–5).  
**Note**: This skill is provisional and requires validation with additional data.
