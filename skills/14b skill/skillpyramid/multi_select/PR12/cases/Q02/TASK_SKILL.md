# Supplier Application Review Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications by evaluating checks against public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submitting findings.  

## Possible Strategies  
1. **Identify applicable checks** based on public attributes using inferred rules from historical data.  
2. **Inspect each applicable check** using the `inspect` tool.  
3. **Compile findings** and evidence IDs from inspections.  
4. **Submit a report** with all applicable checks and a decision (`approve` or `request_changes`).  

## Retrieved Lessons  
- **Check E (Data processing terms)** applies when `data_access` is **personal** or **anonymous** (tested in R02, R04, R11).  
- **Check C (Direct settlement documents)** applies when `settlement_channel` is **direct** (R02, R04).  
- **Check A (Entity identity)** and **B (Account ownership)** may be **always required** (R02) or **conditional on `data_access`** (R04).  
- **Check F (Onsite staff credentials)** applies when `onsite_service` is **true** (R11).  
- **Check D (Platform payment authorization)** applies when `settlement_channel` is **platform** (R02, R10).  

## Execution Checklist  
1. **Identify attributes** from the application:  
   - `settlement_region: domestic`  
   - `settlement_channel: direct`  
   - `data_access: anonymous`  
   - `onsite_service: false`  
   - `supplier_tier: premium`  

2. **Determine applicable checks** based on attributes:  
   - **Check A (Entity identity):** Always required (R02).  
   - **Check B (Account ownership):** Always required (R02).  
   - **Check C (Direct settlement documents):** `settlement_channel: direct` (R02, R04).  
   - **Check E (Data processing terms):** `data_access: anonymous` (R02, R11).  
   - **Check D (Platform payment authorization):** Not applicable (`settlement_channel: direct`).  
   - **Check F (Onsite staff credentials):** Not applicable (`onsite_service: false`).  

3. **Inspect each applicable check** using `inspect(P1, A)`, `inspect(P1, B)`, `inspect(P1, C)`, `inspect(P1, E)`.  

4. **Compile findings** and evidence IDs from inspections.  

5. **Submit report** with:  
   - All applicable checks (A, B, C, E) and their findings/evidence.  
   - Decision:  
     - `approve` if all findings are **consistent**.  
     - `request_changes` if any finding is **defective** (e.g., `subject_identity_mismatch`, `direct_settlement_material_invalid`).  

## Cautions  
- **Avoid assumptions**: A check’s name does not imply its applicability (e.g., `Platform payment authorization` is not required for `settlement_channel: direct`).  
- **Respect budget**: Limit inspections to 12 calls (e.g., 4 inspections + 1 submission = 5 calls).  
- **Handle unresolved dependencies**: If `Check A/B` depends on `supplier_tier` or other attributes, further data is needed (R04).  

Current observations and environment feedback always override this skill.