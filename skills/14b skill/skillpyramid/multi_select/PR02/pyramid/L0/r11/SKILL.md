---
name: multi-select-pr02-r11
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicability Rules Inferred from Trajectory R11

1. **Check C (Direct settlement documents)**  
   - **Applies when:** `settlement_channel` is **direct**  
   - **Observation:** In trajectory R11, `settlement_channel` was **platform**, and the first inspection of Check C received a **reward of 0**, indicating inapplicability. This aligns with the rule that Check C is only required for direct settlements.

2. **Check D (Platform payment authorization)**  
   - **Applies when:** `settlement_channel` is **platform**  
   - **Observation:** In trajectory R11, `settlement_channel` was **platform**, and the first inspection of Check D received a **reward of 1**, confirming applicability. This supports the rule that Check D is required for platform settlements.

3. **Check B (Account ownership)**  
   - **Unresolved:** No clear dependency on the five public attributes is evident from this trajectory. The reward was **1**, but the check’s condition (matching entity IDs) is not tied to any of the listed attributes. Further data is needed to determine if this check is always required or depends on attributes like `supplier_tier`.

4. **Check E (Data processing terms)**  
   - **Unresolved:** Not inspected in this trajectory. If `data_access` is **personal**, this check might be required, but no evidence is available here.

5. **Check F (Onsite staff credentials)**  
   - **Unresolved:** Not inspected in this trajectory. If `onsite_service` is **true**, this check might be required, but no evidence is available here.

6. **Check A (Entity identity)**  
   - **Unresolved:** Not inspected in this trajectory. No dependency on attributes is evident.

---

#### Procedure for Applying Rules and Submitting Reports

1. **Inspect Checks Based on Attributes:**  
   - For **Check C**, inspect if `settlement_channel` is **direct**.  
   - For **Check D**, inspect if `settlement_channel` is **platform**.  
   - For other checks (A, B, E, F), defer to additional evidence or further trajectories to determine attribute dependencies.

2. **Submit Report:**  
   - Include only checks with confirmed applicability (e.g., Check C for direct settlements, Check D for platform settlements).  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a **defective finding**, submit `request_changes`. Otherwise, approve.

---

#### Notes on Unresolved Cases

- **Check B, E, F, A:** No evidence from this trajectory links them to the five public attributes. These checks may require further investigation or additional trajectories to determine their conditions.  
- **Single Example Limitation:** A single trajectory cannot establish "always" or "never" rules. For example, Check B’s reward of **1** in R11 does not confirm it is always required—it may depend on attributes not observed here.  

**Cited Trajectory:** R11 (Steps 1–4).
