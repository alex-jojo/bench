# Sequential Core-Joint Assembly for Vela Product

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-vela through standardized core and joint processing workflows, ensuring all required outputs are generated and submitted.

## Possible Strategies
Follow the sequential core-processing workflow with joint activation and assembly steps to produce a qualified product-vela. The workflow includes core-forming, core-treatment, joint-shaping, joint-activation, unit-assembly, packaging, and final submission.

## Retrieved Lessons
- **sequential-core-processing-workflow**: Provides a fixed sequence for core-processing steps (form_core → treat_core → shape_joint → activate_joint → assemble_unit → package_unit → finish_work_order).
- **sequential-core-processing-schema**: Defines the procedural framework for core-processing with strict sequential dependencies.
- **sequential-core-processing-workflow-for-qualified-product-assembly**: Specifies the required outputs for product-vela qualification (treat_core, form_core, shape_joint, assemble_unit, package_unit, and finish_work_order).

## Execution Checklist
1. **Run form_core** (requires no inputs, as starting_stock is empty)  
   - Produces `output:form_core`  
   - Consumes 1 work unit  

2. **Run treat_core** (requires `output:form_core`)  
   - Produces `output:treat_core`  
   - Consumes 1 work unit  

3. **Run shape_joint** (requires `output:activate_joint` from starting_stock)  
   - Produces `output:shape_joint`  
   - Consumes 1 work unit  

4. **Run activate_joint** (requires no inputs, as starting_stock is empty)  
   - Produces `output:activate_joint`  
   - Consumes 1 work unit  

5. **Run assemble_unit** (requires `output:form_core`, `output:treat_core`, and `output:activate_joint`)  
   - Produces `output:assemble_unit`  
   - Consumes 1 work unit  

6. **Run package_unit** (requires `output:assemble_unit`)  
   - Produces `output:package_unit`  
   - Consumes 1 work unit  

7. **Submit via finish_work_order** (requires all outputs: `output:form_core`, `output:treat_core`, `output:shape_joint`, `output:assemble_unit`, `output:package_unit`)  
   - Consumes 0 work units  

## Cautions
- **Starting Stock**: No pre-existing outputs are available, so all steps must be executed from scratch.  
- **Work Units**: Carefully track usage (24 units available initially).  
- **Sequential Dependencies**: Skip or reorder steps at your own risk; the workflow assumes strict dependency chains.  
- **Calibrate_bench**: Not included in this workflow, as it is not required for product-vela qualification based on the current task.  
- **Redundant Operations**: Repeating completed steps will scrap the workpiece.  
- **Final Submission**: Only use `finish_work_order` when all required outputs are present in `available_outputs`.