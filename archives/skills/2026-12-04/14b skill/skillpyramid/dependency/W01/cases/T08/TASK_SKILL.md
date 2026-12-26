# Product-Luma Assembly Framework  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Sequential product assembly with prerequisite outputs for the product-luma target, leveraging preprocessed core and joint components.  

## Possible Strategies  
Follow the interdependent output sequencing from `sequential-product-assembly-schema`, prioritizing missing steps for product-luma as defined in `dependency-w01-r05`. Ensure all required outputs (`form_core`, `activate_joint`, `shape_joint`, `assemble_unit`, `treat_core`) are present before submission.  

## Retrieved Lessons  
- **sequential-product-assembly-schema** confirms core treatment, joint shaping, and assembly are critical for product-luma.  
- **dependency-w01-r05** specifies the exact sequence for product-luma: `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` → submission.  
- **product-assembly-workflow** emphasizes verifying all acceptance rules and avoiding redundant processing.  

## Execution Checklist  
1. **Verify Starting Stock**: Confirm `treat_core`, `form_core`, and `activate_joint` are present (as per initial observation).  
2. **Execute Missing Steps**:  
   - Run `shape_joint` (not in starting_stock).  
   - Run `assemble_unit` (not in starting_stock).  
3. **Finalize Submission**: Use `finish_work_order` after all required outputs are available.  

## Cautions  
- Avoid repeating completed operations (e.g., `form_core` or `activate_joint`) to prevent workpiece scrapping.  
- Ensure `shape_joint` and `assemble_unit` are executed in sequence; reordering may fail acceptance.  
- If `inspect` reveals unexpected missing outputs, adjust the workflow accordingly.  

Current observations and environment feedback always override this skill.