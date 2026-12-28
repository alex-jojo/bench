---
name: multi-select-pr12-r19
description: |
  Skill Output
---

### Skill Output

**Provisional Skill:**

- **Check A (Entity identity):** Required when `supplier_tier` is "premium".  
  - **Observation:** In the trajectory, the supplier's tier is "premium", and check A was inspected and found consistent (reward 1). This suggests that when `supplier_tier` is "premium", check A applies.  
  - **Unresolved:** No evidence for other tiers (e.g., "standard") in this trajectory.

- **Check C (Direct settlement documents):** Required when `settlement_channel` is "direct".  
  - **Observation:** The application has `settlement_channel` as "direct", and check C was inspected and found consistent (reward 1).  
  - **Unresolved:** No evidence for other channels (e.g., "platform") in this trajectory.

- **Check E (Data processing terms):** Required when `data_access` is not "none".  
  - **Observation:** The application has `data_access` as "none", but check E was inspected and found consistent (reward 0). This implies that when `data_access` is "none", check E does not apply.  
  - **Unresolved:** No evidence for `data_access` values other than "none" in this trajectory.

**Untested Possibilities:**  
- **Check B (Account ownership):** No observations in this trajectory.  
- **Check D (Platform payment authorization):** No observations in this trajectory.  
- **Check F (Onsite staff credentials):** No observations in this trajectory.  

**Rules Ruled Out:**  
- **Check E:** Does not apply when `data_access` is "none".  
- **Check A:** Not required when `supplier_tier` is "standard" (untested in this trajectory).  
- **Check C:** Not required when `settlement_channel` is "platform" (untested in this trajectory).  

**Procedure:**  
1. **Inspect checks** based on the five attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  
2. **Apply checks** when their conditions are met (e.g., `settlement_channel` is "direct" for Check C).  
3. **Submit a report** with findings and evidence IDs for all applicable checks, using `submit_report`.  
4. **Use `inspect`** for each check in any order, ensuring all applicable checks are included.  

**Example Application:**  
For the current application (supplier_tier: "premium", settlement_channel: "direct", data_access: "none"):  
- **Check A** applies (supplier_tier: "premium").  
- **Check C** applies (settlement_channel: "direct").  
- **Check E** does not apply (data_access: "none").  

**Final Report:**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V2"}
  ],
  "decision": "approve"
}
```  
**Note:** This report assumes no defects in the inspected checks. If any finding is defective, use `request_changes`.  

**Citation:** Trajectory ID: R19, Step 3 (Check A), Step 2 (Check C), Step 1 (Check E).
