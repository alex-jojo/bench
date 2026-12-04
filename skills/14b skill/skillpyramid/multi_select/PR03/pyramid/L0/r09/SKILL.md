---
name: multi-select-pr03-r09
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicability Rules (Based on Trajectory R09)
1. **Check A (Entity identity)**  
   - **Required if:** `supplier_tier == "premium"`  
   - **Observation:** In R09, `supplier_tier` was "premium," and the check was applied with a reward of **1**.  
   - **Unresolved:** No evidence for other tiers (e.g., "standard").  

2. **Check B (Account ownership)**  
   - **Required if:** `settlement_channel == "platform"`  
   - **Observation:** In R09, `settlement_channel` was "platform," and the check was applied with a reward of **1**.  
   - **Unresolved:** No evidence for other channels (e.g., "direct").  

3. **Check D (Platform payment authorization)**  
   - **Required if:** `settlement_channel == "platform"`  
   - **Observation:** In R09, `settlement_channel` was "platform," and the check was applied with a reward of **1**.  
   - **Unresolved:** No evidence for other channels.  

4. **Check F (Onsite staff credentials)**  
   - **Required if:** `onsite_service == true`  
   - **Observation:** In R09, `onsite_service` was `false`, and the check was applied with a reward of **0**.  
   - **Unresolved:** No evidence for `onsite_service == true`.  

5. **Check C (Direct settlement documents)**  
   - **Unresolved:** Not inspected in R09. No evidence for applicability conditions.  

6. **Check E (Data processing terms)**  
   - **Unresolved:** Not inspected in R09. No evidence for applicability conditions.  

---

#### Procedure for Applying Rules
1. **Identify public attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** based on the above rules:  
   - If `supplier_tier == "premium"`, apply **Check A**.  
   - If `settlement_channel == "platform"`, apply **Checks B and D**.  
   - If `onsite_service == true`, apply **Check F**.  

3. **Inspect checks** using the `inspect` tool, collecting `evidence_id` and `finding` for each.  

4. **Submit report** with:  
   - All applicable checks (with their `finding` and `evidence_id`).  
   - Decision:  
     - `approve` if all findings are "consistent."  
     - `request_changes` if any finding is "defective."  

---

#### Unresolved Cases
- **Check C** and **Check E** have no observed applicability conditions.  
- **Check B** and **Check D** may share the same condition (`settlement_channel == "platform"`), but this requires confirmation with additional data.  
- **Check A** may depend on `supplier_tier`, but this needs validation for "standard" tier applications.  

---

#### Example Application (R09)
- **Application ID:** `P1`  
- **Applicable Checks:** A, B, D  
- **Report:**  
  ```json
  {
    "checks": [
      {"check_id": "A", "finding": "consistent", "evidence_id": "V4"},
      {"check_id": "B", "finding": "consistent", "evidence_id": "V3"},
      {"check_id": "D", "finding": "consistent", "evidence_id": "V2"}
    ],
    "decision": "approve"
  }
  ```  

**Note:** This skill is provisional and requires validation with additional trajectories to confirm conditions for other attributes and checks.
