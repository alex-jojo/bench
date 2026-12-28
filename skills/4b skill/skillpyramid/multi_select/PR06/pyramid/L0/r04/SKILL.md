---
name: multi-select-pr06-r04
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Based on Public Attributes**
Each check is a Boolean function of at most two of the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`. The following rules are derived from the trajectory:

1. **Check A (Entity Identity)**  
   - **Applicable**: Always required (no public attribute dependency).  
   - **Evidence**: The reward for the first valid inspection was 1, indicating it applies regardless of attributes.  
   - **Unresolved**: No public attribute directly links to this check, but it is consistently applied in the trajectory.

2. **Check B (Account Ownership)**  
   - **Applicable**: When `data_access` is **"personal"**.  
   - **Evidence**: The reward was 1 for this check, and the material showed `applicant_entity_id` and `account_owner_entity_id` matched.  
   - **Unresolved**: No explicit attribute dependency in the trajectory, but the check is tied to `data_access`.

3. **Check C (Direct Settlement Documents)**  
   - **Applicable**: When `settlement_channel` is **"direct"**.  
   - **Evidence**: The reward was 1, and the material confirmed the document was valid for direct payments.  
   - **Unresolved**: No other attribute dependency observed.

4. **Check D (Platform Payment Authorization)**  
   - **Applicable**: When `settlement_channel` is **"platform"**.  
   - **Evidence**: The reward was 0, and the material showed `settlement_channel` was "direct", making this check inapplicable.  
   - **Untested Possibility**: If `settlement_channel` were "platform", this check would apply.

5. **Check E (Data Processing Terms)**  
   - **Applicable**: When `data_access` is **"personal"**.  
   - **Evidence**: The reward was 1, and the material confirmed all required terms were present.  
   - **Unresolved**: No other attribute dependency observed.

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable**: When `onsite_service` is **true**.  
   - **Evidence**: The reward was 0, and the material showed `onsite_service` was true, but the check was not applied.  
   - **Ruled Out**: The check was not applicable in this case, even though the material was consistent. This suggests a dependency on an unobserved attribute (e.g., `supplier_tier` being "premium") or a policy exception.

---

### **Key Distinguishments**
- **Tested Possibility**: Check C is confirmed to apply when `settlement_channel` is "direct" (reward 1).  
- **Ruled Out**: Check F is not applicable here, despite `onsite_service` being true, indicating a dependency on an unobserved attribute (e.g., `supplier_tier` or `data_access` being "anonymous").  
- **Alternative Explanation**: Check F’s inapplicability may stem from a policy exception, not a direct attribute rule, as no public attribute in the trajectory satisfies its conditions.

---

### **Procedure for Applying Rules**
1. **Inspect Checks**: For each check, determine its dependency on two public attributes (e.g., `settlement_channel` and `data_access`).  
2. **Apply Rules**: Use the trajectory’s public attributes to validate applicability (e.g., `settlement_channel` = "direct" → Check C applies).  
3. **Submit Report**: Include only applicable checks, their findings, and evidence IDs. If any check is defective (e.g., Check F), use `request_changes` but complete all applicable checks.  

### **Cited Trajectory**
- **Trajectory ID**: R04, Step 6 (Check D reward 0).  
- **Trajectory ID**: R04, Step 1 (Check F reward 0).  
- **Trajectory ID**: R04, Step 3 (Check E reward 1).  
- **Trajectory ID**: R04, Step 2 (Check B reward 1).  

This skill is grounded in the observed trajectory and policy constraints, preserving unresolved cases for further analysis.
