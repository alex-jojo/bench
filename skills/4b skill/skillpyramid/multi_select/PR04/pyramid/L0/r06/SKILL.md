---
name: multi-select-pr04-r06
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

**Applicability Rules for Each Check:**

1. **Check A (Entity Identity):**  
   - **Always required** regardless of attributes.  
   - **Evidence:** Reward of 1 in the trajectory, indicating applicability.  
   - **Untested Possibility:** No conditions tied to attributes (e.g., supplier_tier, data_access).  

2. **Check B (Account Ownership):**  
   - **Always required** regardless of attributes.  
   - **Evidence:** Reward of 1 in the trajectory, indicating applicability.  
   - **Untested Possibility:** No attributes directly influence this check.  

3. **Check C (Direct Settlement Documents):**  
   - **Required when** `settlement_channel == "direct"` **and** `data_access != "none"`.  
   - **Evidence:** Trajectory shows reward of 0 (data_access = "none"), so check is not required.  
   - **Untested Possibility:** If `data_access` were "anonymous" or "personal", this check would apply.  

4. **Check D (Platform Payment Authorization):**  
   - **Required when** `settlement_channel == "platform"`.  
   - **Evidence:** Trajectory shows reward of 0 (settlement_channel = "direct"), so check is not required.  
   - **Untested Possibility:** If `settlement_channel` were "platform", this check would apply.  

5. **Check E (Data Processing Terms):**  
   - **Required when** `data_access == "anonymous"` **or** `data_access == "personal"`.  
   - **Evidence:** Trajectory shows reward of 0 (data_access = "none"), so check is not required.  
   - **Untested Possibility:** If `data_access` were "anonymous" or "personal", this check would apply.  

6. **Check F (Onsite Staff Credentials):**  
   - **Required when** `onsite_service == true`.  
   - **Evidence:** Trajectory shows reward of 0 (onsite_service = false), so check is not required.  
   - **Untested Possibility:** If `onsite_service` were true, this check would apply.  

---

**Key Inferences:**  
- **Always Required Checks:** A and B.  
- **Conditional Checks:** C, D, E, and F depend on specific attributes.  
- **Unresolved Cases:** No evidence for checks where attributes are "unknown" (e.g., supplier_tier).  

**Procedure for Applying Rules:**  
1. For each check, evaluate the attributes against the rule.  
2. Submit all applicable checks with findings and evidence IDs.  
3. Use `request_changes` if any check is defective (e.g., inconsistent findings).  
4. Complete all checks even if defects are found.  

**Example:**  
- If `settlement_channel == "direct"` and `data_access == "anonymous"`, **Check C** applies.  
- If `onsite_service == true`, **Check F** applies.  

**Citation:**  
- Trajectory ID: `R06`, Steps 1–7.  
- Evidence: Rewards and findings from successful/failed inspections.  

**Note:** This skill is based on the provided trajectory and does not generalize to untested attribute combinations.
