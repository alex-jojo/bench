---
name: multi-select-pr02-r01
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Inferred from Trajectory R01**
1. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R01, `onsite_service: true` triggered inspection of Check F, which returned `finding: consistent` and reward `1`.  
   - **Unresolved**: No evidence yet for cases where `onsite_service: false`.  

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In R01, `data_access: personal` triggered inspection of Check E, which returned `finding: consistent` and reward `1`.  
   - **Unresolved**: No evidence yet for `data_access: anonymous` or `none`.  

3. **Check B (Account ownership)**  
   - **Applies when**: `supplier_tier` is **premium** (tentative).  
   - **Observation**: In R01, `supplier_tier: premium` triggered inspection of Check B, which returned `finding: consistent` and reward `1`.  
   - **Unresolved**: No evidence yet for `supplier_tier: standard`.  

#### **Untested Checks**  
- **Check A (Entity identity)**: No inspection in R01.  
- **Check C (Direct settlement documents)**: No inspection in R01.  
- **Check D (Platform payment authorization)**: No inspection in R01.  

#### **Procedure for Future Applications**  
1. **Inspect checks based on attributes**:  
   - If `onsite_service: true`, inspect **Check F**.  
   - If `data_access: personal`, inspect **Check E**.  
   - If `supplier_tier: premium`, inspect **Check B**.  

2. **Submit report**:  
   - Include only checks that passed inspection (e.g., F, E, B in R01).  
   - Decision: `approve` if all applicable checks are `consistent`.  

#### **Caveats**  
- **No general rules**: Single examples (e.g., R01) cannot confirm always/never rules.  
- **Preserve alternatives**: For untested checks (A, C, D), wait for additional trajectories to confirm conditions.  
- **Material validity**: A defective material (e.g., invalid terms in Check E) can still earn reward `1` if inspected.  

#### **Cited Evidence**  
- Trajectory R01:  
  - Step 1: Check F applied when `onsite_service: true` (reward `1`).  
  - Step 2: Check B applied when `supplier_tier: premium` (reward `1`).  
  - Step 3: Check E applied when `data_access: personal` (reward `1`).
