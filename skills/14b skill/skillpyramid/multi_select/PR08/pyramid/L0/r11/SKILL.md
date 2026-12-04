---
name: multi-select-pr08-r11
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicability Rules Derived from Trajectory R11

1. **Check C (Direct settlement documents)** applies when `settlement_channel` is **"direct"**.  
   - **Observation**: In trajectory R11, `settlement_channel` was "direct", and the check was applicable (reward = 1).  
   - **Evidence**: The inspection for check C returned a "consistent" finding with valid document data.  
   - **Unresolved**: No other conditions (e.g., `settlement_region`) were tested for this check in this episode.

2. **Check A (Entity identity)** and **Check B (Account ownership)**:  
   - **Observation**: Both checks were applicable in this episode, but their applicability is **not tied to any tested public attributes** (e.g., `data_access` was "none", `supplier_tier` was "standard").  
   - **Unresolved**: No attribute conditions were observed to determine their applicability. These checks may be **always required**, but this cannot be confirmed from a single episode.

3. **Checks D, E, F**:  
   - **Unresolved**: No inspections or observations were recorded for these checks in this trajectory. Their applicability conditions remain unknown.

#### Procedure for Applying Rules and Submitting Reports

- **Step 1**: Inspect checks based on observed attribute conditions:  
  - Use **Check C** when `settlement_channel` is "direct".  
  - For other checks (A, B, D, E, F), **inspect all** if no attribute conditions are known.  

- **Step 2**: Collect findings and evidence IDs from successful inspections.  
  - Example: For Check C, use `evidence_id` "V2" (from trajectory R11).  

- **Step 3**: Submit a report with **only applicable checks** (those with reward = 1 or defective material).  
  - Decision:  
    - **Approve** if all applicable checks have "consistent" findings.  
    - **Request changes** if any applicable check has a "defective" finding.  

#### Notes on Unresolved Cases

- **Check A and B**: Require further data to determine if their applicability depends on attributes like `data_access`, `supplier_tier`, or others.  
- **Checks D, E, F**: Need additional trajectories to infer their conditions.  

#### Cited Evidence

- Trajectory R11, steps 1–3:  
  - Check C applied when `settlement_channel` was "direct" (reward = 1).  
  - Checks A and B were applicable without clear attribute links.  

This skill preserves alternative explanations and avoids overgeneralization from limited data.
