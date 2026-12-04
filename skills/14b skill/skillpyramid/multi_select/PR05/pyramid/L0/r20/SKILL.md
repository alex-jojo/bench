---
name: multi-select-pr05-r20
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Observed Applicability Rules**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In trajectory R20, `settlement_channel: direct` triggered check C (reward: 1).  
   - **Evidence**: `observation.facts` for check C included valid document details (`valid_on_application_date: true`).

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In trajectory R20, `onsite_service: false` meant check F was **not required** (no inspection).  
   - **Evidence**: No inspection attempt for check F in this case.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal** or **anonymous**.  
   - **Observation**: In trajectory R20, `data_access: none` meant check E was **not required** (no inspection).  
   - **Evidence**: No inspection attempt for check E in this case.

4. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In trajectory R20, `settlement_channel: direct` meant check D was **not required** (no inspection).  
   - **Evidence**: No inspection attempt for check D in this case.

#### **Unresolved Conditions**
- **Check A (Entity identity)**:  
  - **Observed**: Applied in trajectory R20 (`reward: 1`).  
  - **Unresolved**: No attribute correlation determined. Could be always required or tied to `data_access` (but `data_access: none` here).  
  - **Possibility**: May apply to all applications, but insufficient data to confirm.

- **Check B (Account ownership)**:  
  - **Observed**: Applied in trajectory R20 (`reward: 1`).  
  - **Unresolved**: No attribute correlation determined. Could be always required or tied to `supplier_tier` (but `supplier_tier: standard` here).  
  - **Possibility**: May apply to all applications, but insufficient data to confirm.

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application:  
   - `settlement_channel`, `onsite_service`, `data_access`, `supplier_tier`, `settlement_region`.

2. **Select applicable checks** based on observed rules:  
   - **Check C**: If `settlement_channel: direct`, inspect.  
   - **Check F**: If `onsite_service: true`, inspect.  
   - **Check E**: If `data_access: personal` or `anonymous`, inspect.  
   - **Check D**: If `settlement_channel: platform`, inspect.  

3. **For unresolved checks (A, B)**:  
   - **Inspect** as observed in trajectory R20 (no attribute-based rule confirmed).  

4. **Submit report** with findings and evidence IDs from inspections.  
   - **Decision**: `approve` if all applicable checks are consistent; `request_changes` if any defective material is found.

#### **Unresolved Cases**
- **Check A and B**: No attribute-based rule confirmed due to single example. Could be always required or tied to untested conditions (e.g., `supplier_tier: premium`).  
- **Check E and D**: No evidence for `data_access: personal` or `settlement_channel: platform` in this trajectory.  

#### **Citations**
- Trajectory R20, steps 1–4:  
  - Check C applied due to `settlement_channel: direct` (reward: 1).  
  - Check A and B applied without attribute correlation (reward: 1 each).  
  - Checks D, E, F not applied due to attribute values (`settlement_channel: direct`, `data_access: none`, `onsite_service: false`).  

This skill is provisional and must be validated with additional trajectories.
