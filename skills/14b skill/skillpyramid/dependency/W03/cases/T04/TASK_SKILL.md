# Product-Luma Assembly Framework  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Product-assembly for `product-luma` using pre-present `output:treat_core` and required sequential processing.  

## Possible Strategies  
Build on pre-existing `output:treat_core` by sequentially executing:  
1. Core-forming (`form_core`)  
2. Joint-shaping (`shape_joint`)  
3. Joint-activation (`activate_joint`)  
4. Unit-assembly (`assemble_unit`)  
5. Tuning (`tune_unit`)  
6. Packaging (`package_unit`)  
7. Final submission via `finish_work_order`  

## Retrieved Lessons  
- **dependency-w03-r19**: Confirmed `treat_core` and `form_core` are prerequisites for `product-luma`, along with `shape_joint` and `activate_joint`.  
- **dependency-w03-r09**: Validated that `shape_joint`, `form_core`, and `assemble_unit` are required in sequence to meet acceptance rules.  

## Execution Checklist  
1. **Inspect** to confirm `output:treat_core` is present in starting stock.  
2. **Run `form_core`** to produce `output:form_core` (required for product-luma).  
3. **Run `shape_joint`** to produce `output:shape_joint`.  
4. **Run `activate_joint`** to produce `output:activate_joint`.  
5. **Run `assemble_unit`** to produce `output:assemble_unit`.  
6. **Run `tune_unit`** (if required by acceptance rules).  
7. **Run `package_unit`** to produce `output:package_unit`.  
8. **Submit via `finish_work_order`** once all required outputs are available.  

## Cautions  
- Avoid repeating operations (e.g., `treat_core` or `form_core`) to prevent scrapping the workpiece.  
- Ensure `output:form_core` is completed before proceeding to joint-shaping steps.  
- Verify `work_units` are sufficient for remaining steps (current limit: 24).  
- If `finish_work_order` fails, inspect available_outputs to identify missing prerequisites.  

Current observations and environment feedback always override this skill.