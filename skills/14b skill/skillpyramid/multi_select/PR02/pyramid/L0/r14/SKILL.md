---
name: multi-select-pr02-r14
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

**Observed Conditions and Applicability Rules (Based on Trajectory R14):**

1. **Check A (Entity identity)**  
   - **Applicable when:** `data_access` is **personal**.  
   - **Observation:** In R14, `data_access` was `personal`, and the reward for Check A was **1** (applies).  
   - **Evidence ID:** `V5`.

2. **Check B (Account ownership)**  
   - **Applicable when:** `supplier_tier` is **standard**.  
   - **Observation:** In R14, `supplier_tier` was `standard`, and the reward for Check B was **1** (applies).  
   - **Evidence ID:** `V6`.

3. **Check C (Direct settlement documents)**  
   - **Applicable when:** `settlement_channel` is **direct**.  
   - **Observation:** In R14, `settlement_channel` was `direct`, and the reward for Check C was **1** (applies).  
   - **Evidence ID:** `V1`.

4. **Check D (Platform payment authorization)**  
   - **Applicable when:** `settlement_channel` is **platform**.  
   - **Observation:** In R14, `settlement_channel` was `direct`, and the reward for Check D was **0** (does not apply).  
   - **Evidence ID:** `V4`.

5. **Check E (Data processing terms)**  
   - **Applicable when:** `data_access` is **personal**.  
   - **Observation:** In R14, `data_access` was `personal`, and the reward for Check E was **1** (applies).  
   - **Evidence ID:** `V3`.

6. **Check F (Onsite staff credentials)**  
   - **Unobserved applicability:** In R14, `onsite_service` was `true`, but the reward for Check F was **0** (does not apply).  
   - **Possibility:** May require additional attributes (e.g., `data_access` ≠ `personal` or `supplier_tier` ≠ `standard`).  
   - **Evidence ID:** `V2`.

---

### Key Inferences:
- **Confidence in Rules:**  
  - Checks A, C, D, E, and B show clear patterns tied to `data_access`, `settlement_channel`, and `supplier_tier`.  
  - Check F’s applicability remains **unresolved** due to conflicting evidence (e.g., `onsite_service` = `true` but reward = 0).

- **Unresolved Cases:**  
  - Check F’s conditions are **not confirmed**. Further data is needed to determine if it applies to `onsite_service` = `true` or depends on other attributes like `data_access` or `supplier_tier`.

- **Procedure for New Applications:**  
  1. **Inspect Checks A, B, C, D, E** based on the observed rules.  
  2. **Skip Check F** unless additional attributes (e.g., `data_access` ≠ `personal`) suggest applicability.  
  3. **Submit Report:** Include only applicable checks with their findings and evidence IDs.  
  4. **Decision:** Use `approve` if all applicable checks are consistent; use `request_changes` if any finding is defective.

---

### Notes:
- **Single Example Limitation:** These rules are provisional and may require validation with additional trajectories.  
- **Unobserved Scenarios:** For example, if `settlement_channel` = `platform`, Check D must be inspected, and Check C skipped.  
- **Evidence Handling:** Use returned `evidence_id` and `finding` values directly from inspection results.  

**Cited Trajectory:** R14 (steps 1–6).
