---
name: dependency-w01-r07
description: |
  Provisional Skill: Product-Nova Assembly Sequence
---

### Provisional Skill: Product-Nova Assembly Sequence

**Observed Rule:**  
When starting stock includes `output:form_core`, `output:calibrate_bench`, and `output:treat_core`, the required `product-nova` can be achieved by sequentially executing:  
1. `activate_joint`  
2. `shape_joint`  
3. `assemble_unit`  
4. `tune_unit`  
5. Submit via `finish_work_order`  

**Applicability:**  
- Pre-existing outputs (`form_core`, `calibrate_bench`, `treat_core`) are prerequisites.  
- The sequence of four processing steps (activating, shaping, assembling, tuning) completes the necessary derived outputs.  
- Submission via `finish_work_order` is valid when all required outputs are present.  

**Unresolved Cases:**  
- **Untested Possibility:** Alternative sequences (e.g., reordering `assemble_unit` and `tune_unit`) or substituting tools (e.g., using `package_unit` instead of `tune_unit`) may also succeed.  
- **Ruled Out:** No evidence supports skipping any step (e.g., omitting `shape_joint`), as this would leave `output:shape_joint` incomplete.  

**Constraints:**  
- This rule applies only to this instance’s fixed acceptance conditions.  
- A single example cannot confirm universal dependencies; further testing is needed.
