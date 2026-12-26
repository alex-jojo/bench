# Product-Luma Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma by sequentially processing core-forming, assembly, and packaging steps, leveraging pre-supplied starting stock to meet acceptance criteria.

## Possible Strategies
1. **Core Preparation**: Use `treat_core` (pre-supplied) to ensure core treatment is already complete.  
2. **Core Formation**: Apply `form_core` to generate the formed core output.  
3. **Unit Assembly**: Execute `assemble_unit` to create the assembly-station output.  
4. **Final Packaging**: Complete `package_unit` to generate the packaging-station output.  
5. **Delivery Submission**: Use `finish_work_order` to submit the fully assembled product when all required outputs are present.  

## Retrieved Lessons
- **product-assembly-workflow-pattern**: Ensures sequential tool-based processing for core treatment, forming, assembly, and packaging.  
- **dependency-w10-r05**: Confirms that `form_core` and `assemble_unit` are sufficient for product-luma qualification, bypassing unnecessary steps like `shape_joint` or `calibrate_bench`.  

## Execution Checklist
- **Check**: `treat_core` is pre-supplied (starting stock).  
- **Action**: Run `form_core` to generate `output:form_core`.  
- **Check**: `form_core` output is available.  
- **Action**: Run `assemble_unit` to generate `output:assemble_unit`.  
- **Check**: `assemble_unit` output is available.  
- **Action**: Run `package_unit` to generate `output:package_unit`.  
- **Check**: All required outputs (`output:package_unit`, `output:assemble_unit`, `output:treat_core`) are present.  
- **Action**: Submit via `finish_work_order` to complete the work order.  

## Cautions
- Missing prerequisites (e.g., `treat_core` not pre-supplied) will scrap the workpiece.  
- Out-of-order processing (e.g., `assemble_unit` before `form_core`) is invalid.  
- Track work_units carefully; each processing step consumes one unit.  
- If `inspect` reveals missing outputs, re-order steps to resolve dependencies.  
- Do not skip `form_core` or `assemble_unit` unless explicitly allowed by acceptance rules.  

Current observations and environment feedback always override this skill.