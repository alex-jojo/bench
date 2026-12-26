# Product-Solis Manufacturing Protocol  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing a qualified product-solis through core and joint component processing with optimal resource usage  

## Possible Strategies  
1. Process core components (form and treat) sequentially  
2. Prepare joint components (shape and activate) in parallel  
3. Assemble and package using validated sequences  
4. Submit via finish_work_order when all requirements are met  

## Retrieved Lessons  
- Core processing requires form_core followed by treat_core (dependency-w03-r18)  
- Joint activation (activate_joint) is prerequisite for assembly (dependency-w03-r03)  
- Assembly sequences must produce assemble_unit output for packaging (dependency-w03-r09)  

## Execution Checklist  
1. Use `form_core` to create initial core output (requires no inputs, produces output:form_core)  
2. Apply `treat_core` to processed core output (requires output:form_core, produces output:treat_core)  
3. Run `shape_joint` to prepare joint component (requires no inputs, produces output:shape_joint)  
4. Execute `activate_joint` for functional joint (requires output:shape_joint, produces output:activate_joint)  
5. Assemble using `assemble_unit` with core and joint outputs (requires output:treat_core and output:activate_joint, produces output:assemble_unit)  
6. Package final product with `package_unit` (requires output:assemble_unit, produces output:package_unit)  
7. Submit via `finish_work_order` when all required outputs are available (requires output:package_unit and all intermediate outputs)  

## Cautions  
- Never repeat completed operations (scraps workpiece)  
- Verify output availability before proceeding (use `inspect` if needed)  
- Monitor work_units (max 24) and remaining calls (max 32)  
- Ensure all prerequisites are met before assembly (e.g., output:treat_core and output:activate_joint)  
- Use `inspect` to validate intermediate outputs if progress stalls  

Current observations and environment feedback always override this skill.