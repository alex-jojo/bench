# Product-Solis Core and Joint Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a product-solis by completing core and joint processing steps, leveraging the pre-present treated core output.

## Possible Strategies
Build on the pre-present treated core by completing joint shaping, activation, unit assembly, tuning, and packaging in sequence to meet product-solis acceptance rules.

## Retrieved Lessons
- **dependency-w03-r18** confirms that core and joint processing (treat_core, form_core, shape_joint, activate_joint) are foundational, but assembly/packaging steps may be required for product-solis.
- **dependency-w03-r04** indicates that shaping the joint is required when the activated joint is present, implying a dependency between shape_joint and activate_joint.
- **dependency-w03-r03** suggests direct activation of the joint is possible when no prerequisites are listed, but this may depend on context.

## Execution Checklist
1. **Verify Treated Core Availability**  
   Confirm `output:treat_core` is present in starting_stock (it is).

2. **Shape Joint**  
   Run `shape_joint` to produce `output:shape_joint`. This step is critical for product-solis acceptance (per dependency-w03-r04).

3. **Activate Shaped Joint**  
   Run `activate_joint` on `output:shape_joint` to produce `output:activate_joint`. This ensures joint activation is completed after shaping.

4. **Assemble Unit**  
   Run `assemble_unit` to produce `output:assemble_unit`. This step may be required for product-solis acceptance (per dependency-w03-r19).

5. **Tune Assembled Unit**  
   Run `tune_unit` to produce `output:tune_unit`. This step may be part of the acceptance rule for product-solis.

6. **Package Final Product**  
   Run `package_unit` to produce `output:package_unit`. Packaging is likely a prerequisite for submission.

7. **Submit via finish_work_order**  
   Use `finish_work_order` to submit the product-solis target. Ensure all required outputs are present in available_outputs.

## Cautions
- Avoid repeating operations (e.g., re-running `treat_core` or `shape_joint`) as this would scrap the workpiece.
- Verify that each step’s output is available before proceeding (e.g., `output:shape_joint` must exist before `activate_joint`).
- Monitor work unit consumption to avoid failed operations (e.g., ensure at least 6 work units remain for the 6 steps).
- If `finish_work_order` fails, inspect available_outputs to identify missing required outputs for product-solis.

Current observations and environment feedback always override this skill.