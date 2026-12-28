---
name: multi-select-pr07-r18
description: |
  Skill: Determining Applicability of Supplier Checks Based on Public Attributes
---

### Skill: Determining Applicability of Supplier Checks Based on Public Attributes  

#### **Applicability Rules**  
1. **Check A (Entity Identity)**  
   - **Always Required**  
   - **Evidence**: The check was successfully inspected (reward 1) in all steps, regardless of other attributes. The supplier’s name matched the credential, and the check passed.  

2. **Check B (Account Ownership)**  
   - **Always Required**  
   - **Evidence**: The check was applied (reward 1) in the trajectory, with matching entity IDs. No attribute in the application (e.g., `settlement_region`, `data_access`, etc.) directly influenced this check’s applicability.  

3. **Check C (Direct Settlement Documents)**  
   - **Not Required When `settlement_channel = "platform"`**  
   - **Evidence**: The check was inspected (step 4), but the reward was **0**, indicating it was not applicable. The application’s `settlement_channel` is "platform," and the check failed (reward 0). This suggests the check is only required when `settlement_channel = "direct"`.  

4. **Check D (Platform Payment Authorization)**  
   - **Required When `settlement_channel = "platform"`**  
   - **Evidence**: The check was applied (reward 1) in the trajectory, with matching authorized entities and verified signatures. The application’s `settlement_channel` is "platform," confirming this rule.  

5. **Check E (Data Processing Terms)**  
   - **Required When `data_access = "anonymous"`**  
   - **Evidence**: The check was applied (reward 1) in the trajectory, with all required terms (purpose limitation, access control, deletion) present. The application’s `data_access` is "anonymous," aligning with this rule.  

6. **Check F (Onsite Staff Credentials)**  
   - **Required When `onsite_service = true`**  
   - **Evidence**: The check was applied (reward 1) in the trajectory, with valid employer and credential details. The application’s `onsite_service` is "true," confirming this rule.  

---

#### **Untested Possibility**  
- **Check C (Direct Settlement Documents)**:  
  - **Untested**: The trajectory only includes one case where `settlement_channel = "platform"` (reward 0). A single example cannot confirm a general rule. Future cases with `settlement_channel = "direct"` may require this check.  

---

#### **Evidence Rules Out**  
- **Check C is not required when `settlement_channel = "platform"`** (based on the trajectory’s reward of 0 for this case).  

---

#### **Procedure for Applying Rules**  
1. **Inspect all checks** in any order.  
2. **Apply checks based on public attributes**:  
   - Use `settlement_channel` to determine if Check C or D is required.  
   - Use `data_access` to determine if Check E is required.  
   - Use `onsite_service` to determine if Check F is required.  
   - Check A and B are always required.  
3. **Submit a report** with findings and evidence IDs for all applicable checks.  
4. **Decision**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request Changes** if any check is defective (e.g., inconsistent findings).  

---

#### **Unresolved Cases**  
- **Check C**: No evidence for `settlement_channel = "direct"`.  
- **Check A and B**: No attribute in the application directly influences their applicability, but they are always required.  

**Cited Trajectory**: R18, step 4 (Check C, reward 0) and step 6 (Check D, reward 1).
