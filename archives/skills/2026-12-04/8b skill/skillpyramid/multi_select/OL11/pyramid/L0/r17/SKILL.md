---
name: multi-select-ol11-r17
description: |
  Skill: Onboarding Letter Section Inclusion Rules
---

### Skill: Onboarding Letter Section Inclusion Rules  
**Supported Rules:**  
1. **Always Required Sections:**  
   - Section `a` (Position and Start Date) is always included.  
   - Section `b` (Contact Information) is always included.  

2. **Cross-City Move Triggers:**  
   - If `cross_city_move` is true, include **section `e`** (Relocation Contact and Deadline) and **section `f`** (Access Slot).  

**Excluded Possibilities:**  
- **Section `d` (Equipment/Training):** Not included because `cohort_training` and `company_equipment` are both false.  
- **Section `c` (Relocation Support):** Not included despite `cross_city_move` being true, as `support_requested` is false.  

**Unresolved Alternatives:**  
- Could `normally_remote` (true) affect inclusion of sections like `f` (access slot)? The evidence does not clarify this.  
- Could other attribute combinations (e.g., `support_requested` true) require additional sections? Not tested here.  

**Evidence:**  
- Trajectory `R17` includes sections `a`, `b`, `e`, and `f` when `cross_city_move` is true, regardless of `support_requested` being false.  
- Sections `d` and `c` are omitted, aligning with `cohort_training`/`company_equipment` being false.  

**Caveats:**  
- A single example cannot confirm "always" or "never" rules.  
- Section `f` (access slot) is included even though `normally_remote` is true, suggesting it may apply to remote workers.  

**Trajectory Reference:**  
- `R17` (task_success: true) confirms inclusion of `a`, `b`, `e`, and `f` under the given conditions.
