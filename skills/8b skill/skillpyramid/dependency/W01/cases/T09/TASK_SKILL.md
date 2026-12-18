# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by executing core formation, joint shaping, assembly, treatment, tuning, packaging, and delivery in dependency order using available processing tools.

## Possible Strategies
1. **Core Formation**: Start with `form_core` to create the formed core, assuming `treat_core` is not required (as starting_stock is empty). 
2. **Joint Preparation**: Execute `shape_joint` and `activate_joint` to prepare joints for assembly.
3. **Assembly**: Use `assemble_unit` to combine the core and joints.
4. **Tuning**: Apply `tune_unit` to refine the assembled unit.
5. **Packaging**: Run `package_unit` to finalize preparation for delivery.
6. **Delivery**: Submit the product using `deliver` after all intermediate outputs are available.

## Retrieved Lessons
- **Dependency-w01-r02**: If `treat_core` were present, `form_core` could be applied directly. However, since starting_stock is empty, `form_core` is executed first.
- **Dependency-w01-r20**: Packaging (`package_unit`) is a prerequisite for delivery. Ensure `package_unit` is completed before using `deliver`.
- **Dependency-w01-r08**: The sequence `shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver` is critical for delivery acceptance.
- **Dependency-w01-r05**: The `assemble_unit` step is essential for product qualification, requiring shaped joints and formed cores.

## Execution Checklist
1. **Form Core**: Execute `form_core` to produce `output:form_core` (no prerequisites needed as starting_stock is empty).  
   - Check: Confirm `form_core` completes without errors.  
2. **Shape Joint**: Run `shape_joint` to produce `output:shape_joint`.  
   - Check: Ensure `shape_joint` completes successfully.  
3. **Activate Joint**: Use `activate_joint` to produce `output:activate_joint`.  
   - Check: Verify `activate_joint` completes without errors.  
4. **Assemble Unit**: Execute `assemble_unit` with `form_core` and `shape_joint` as inputs.  
   - Check: Confirm `assemble_unit` completes successfully.  
5. **Tune Unit**: Run `tune_unit` to refine the assembled unit.  
   - Check: Ensure `tune_unit` completes without errors.  
6. **Package Unit**: Use `package_unit` to prepare the product for delivery.  
   - Check: Verify `package_unit` completes successfully.  
7. **Deliver**: Submit the product using `deliver` after all intermediate outputs are available.  
   - Check: Confirm `deliver` completes without errors and meets acceptance criteria.

## Cautions
- **Prerequisite Checks**: Ensure all required inputs (e.g., `form_core`, `shape_joint`) are available before executing subsequent steps.  
- **Work Units**: Monitor remaining work units (24 available) to avoid exceeding limits.  
- **Call Limits**: Use remaining calls (32) efficiently to avoid premature termination.  
- **Redundancy**: Avoid repeating completed operations (e.g., `form_core` again) to prevent workpiece scrap.  
- **Packaging Requirement**: Always execute `package_unit` before `deliver` to meet delivery acceptance rules.  
Current observations and environment feedback always override this skill.