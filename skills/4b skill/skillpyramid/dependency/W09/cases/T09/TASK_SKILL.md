# Product Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A standardized framework for assembling products through sequential processing of core, joint, and calibration steps, culminating in packaging and delivery.

## Possible Strategies
Follow the dependency chain of core formation → treatment → joint shaping → activation → assembly → packaging → delivery, ensuring all required outputs are generated and the deliver tool is successfully executed.

## Retrieved Lessons
- **product-assembly-pattern**: Defines the core processing (form_core, treat_core), joint shaping (activate_joint, shape_joint), calibration (calibrate_bench), assembly (assemble_unit), tuning (tune_unit), packaging (package_unit), and delivery (deliver) sequence.
- **structured-sequential-product-assembly**: Reinforces the necessity of sequential processing to avoid missing prerequisites and ensure valid output dependencies.
- **dependency-w09-r08**: Confirms that the sequence `form_core → treat_core → activate_joint → shape_joint → calibrate_bench → assemble_unit → tune_unit → package_unit → deliver` is valid and meets the target.

## Execution Checklist
1. **Core Processing**: Execute `form_core` to generate `output:form_core`.  
2. **Core Treatment**: Execute `treat_core` to generate `output:treat_core`.  
3. **Joint Activation**: Execute `activate_joint` to generate `output:activate_joint`.  
4. **Joint Shaping**: Execute `shape_joint` to generate `output:shape_joint`.  
5. **Calibration**: Execute `calibrate_bench` to generate `output:calibrate_bench`.  
6. **Assembly**: Execute `assemble_unit` to generate `output:assemble_unit`.  
7. **Tuning**: Execute `tune_unit` to generate `output:tune_unit`.  
8. **Packaging**: Execute `package_unit` to generate `output:package_unit`.  
9. **Delivery**: Execute `deliver` to submit the packaged product for acceptance.

## Cautions
- Processing steps are single-use; incorrect ordering or missing steps will scrap the workpiece.  
- Ensure all required outputs (`form_core`, `treat_core`, `activate_joint`, `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, `package_unit`) are present before submission.  
- Optimize work unit usage (each processing step costs 1 work unit; deliver is free) to meet remaining_calls and resource constraints.  
- Independent operations (e.g., `calibrate_bench`, `tune_unit`) may be reordered legally if dependencies are met, but the core sequence must be followed to avoid invalidation.  

Current observations and environment feedback always override this skill.