# Assembly-Station Output Production  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing-assemble task to produce `output:assemble_unit` when the starting stock includes `output:treat_core` and no other processing has been performed.  

## Possible Strategies  
1. **Verify** the presence of `output:treat_core` via inspection.  
2. **Execute** prerequisite steps (`form_core` → `shape_joint`) if missing, as inferred from retrieved skills.  
3. **Run** `assemble_unit` once all prerequisites are satisfied.  
4. **Submit** using `finish_work_order` after successful assembly.  

## Retrieved Lessons  
- **dependency-w05-r05** (Assembly-Station Output Production): Confirms that `assemble_unit` depends on prior completion of `treat_core`, `form_core`, and `shape_joint`.  
- **dependency-w05-r14** (Assembly-Station Prerequisite Dependency): Highlights that `assemble_unit` requires `output:shape_joint`, not `output:activate_joint`.  

## Execution Checklist  
1. **Inspect** to confirm `output:treat_core` is available in starting stock.  
2. **Check** if `output:form_core` exists:  
   - If missing, execute `form_core` (requires no inputs, produces `output:form_core`).  
3. **Check** if `output:shape_joint` exists:  
   - If missing, execute `shape_joint` (requires no inputs, produces `output:shape_joint`).  
4. **Execute** `assemble_unit` (requires `output:form_core` and `output:shape_joint`, produces `output:assemble_unit`).  
5. **Submit** using `finish_work_order` once `output:assemble_unit` is available.  

## Cautions  
- Ensure `form_core` and `shape_joint` are executed before `assemble_unit`; skipping them will result in a "missing_processing_prerequisite" error.  
- Repeating operations (e.g., re-running `form_core`) will permanently scrap the workpiece.  
- Verify work units are sufficient (minimum 3 calls: `form_core`, `shape_joint`, `assemble_unit`).  

Current observations and environment feedback always override this skill.