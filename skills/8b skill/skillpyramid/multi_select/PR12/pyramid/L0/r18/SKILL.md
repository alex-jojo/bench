---
name: multi-select-pr12-r18
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

**Rules for Check Applicability:**

1. **Check A (Entity identity):**  
   - **Applicable always.**  
   - *Observation:* In trajectory R18, Check A was inspected with reward 1, indicating it applies regardless of attributes. No conflicting evidence exists in this dataset.

2. **Check B (Account ownership):**  
   - **Applicable if `supplier_tier == "standard"`.**  
   - *Observation:* In R18, `supplier_tier` was "standard" and Check B applied (reward 1). No evidence of applicability when `supplier_tier == "premium"` exists here.

3. **Check C (Direct settlement documents):**  
   - **Applicable if `settlement_channel == "platform"`.**  
   - *Observation:* In R18, `settlement_channel` was "direct" and Check C was not applicable (reward 0). No evidence of applicability when `settlement_channel == "direct"` exists here.

4. **Check D (Platform payment authorization):**  
   - **Applicable if `settlement_channel == "platform"`.**  
   - *Observation:* In R18, `settlement_channel` was "direct" and Check D was not applicable (reward 0). No evidence of applicability when `settlement_channel == "direct"` exists here.

5. **Check E (Data processing terms):**  
   - **Applicable if `data_access == "personal"`.**  
   - *Observation:* In R18, `data_access` was "personal" and Check E applied (reward 1). No evidence of applicability when `data_access == "none"` or "anonymous" exists here.

6. **Check F (Onsite staff credentials):**  
   - **Applicable if `onsite_service == false`.**  
   - *Observation:* In R18, `onsite_service` was `true` and Check F was not applicable (reward 0). No evidence of applicability when `onsite_service == true` exists here.

---

**Unresolved Cases:**  
- **Check B:** No data exists to test applicability when `supplier_tier == "premium"`.  
- **Check F:** No data exists to test applicability when `onsite_service == false`.  
- **Check C/D:** No data exists to test applicability when `settlement_channel == "platform"`.  

**Distinguished Possibilities:**  
- **Ruled out:** Check F is not applicable when `onsite_service == true` (confirmed in R18).  
- **Untested:** Applicability of Check B when `supplier_tier == "premium"` and Check C/D when `settlement_channel == "platform"` remains unresolved.  

**Procedure for New Applications:**  
1. Inspect checks based on the above rules.  
2. Submit a report with all applicable checks, their findings, and evidence IDs.  
3. Use `request_changes` if any applicable finding is defective; otherwise, approve.  

**Citations:**  
- Trajectory R18, steps 1–7.  
- Observations for Check B (step 1, reward 1), Check F (step 2, reward 0), Check C (step 4, reward 0), Check D (step 6, reward 0), Check E (step 3, reward 1), and Check A (step 5, reward 1).  

**Note:** This skill is provisional and derived from limited data. Additional trajectories may refine or contradict these rules.
