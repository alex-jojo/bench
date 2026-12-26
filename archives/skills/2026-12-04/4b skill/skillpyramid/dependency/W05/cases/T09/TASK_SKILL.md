# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To produce and deliver a qualified product by executing the required processing steps in sequence, ensuring all prerequisite outputs are generated and submitted via the deliver tool.

## Possible Strategies
Follow the required processing flow from core formation to final delivery, ensuring all prerequisite outputs are generated in sequence. Use the starting stock outputs (activate_joint, treat_core) as initial inputs where available. Execute tools in the order of form_core → shape_joint → assemble_unit → calibrate_bench → package_unit → deliver.

## Retrieved Lessons
- **dependency-w05-r09**: The delivery workflow requires sequential execution of form_core, shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit, and deliver. Starting stock provides activate_joint and treat_core as prerequisites.
- **dependency-w05-r05**: The assembly-station output (assemble_unit) requires treat_core, form_core, shape_joint, and activate_joint. These are fulfilled by prior steps.
- **dependency-w05-r10**: The qualified product requires all outputs in the acceptance rule, including package_unit, assemble_unit, and calibrate_bench.

## Execution Checklist
1. **Check available outputs**: Confirm that `output:activate_joint` (from starting stock) and `output:treat_core` (from starting stock) are available.
2. **Run form_core**: Execute `form_core` using `output:treat_core` as input. This produces `output:form_core`.
3. **Run shape_joint**: Execute `shape_joint` using `output:activate_joint` as input. This produces `output:shape_joint`.
4. **Run assemble_unit**: Execute `assemble_unit` using `output:form_core`, `output:shape_joint`, and `output:activate_joint` as inputs. This produces `output:assemble_unit`.
5. **Run calibrate_bench**: Execute `calibrate_bench` to produce `output:calibrate_bench` (required for assembly).
6. **Run package_unit**: Execute `package_unit` using `output:assemble_unit` and `output:calibrate_bench` as inputs. This produces `output:package_unit`.
7. **Submit via deliver**: Use `deliver` to submit the final product for delivery acceptance.

## Cautions
- Ensure all prerequisite outputs are generated before proceeding to the next step. Skipping required steps (e.g., calibrate_bench) will fail delivery acceptance.
- Do not repeat completed operations or attempt processing with missing prerequisites, as this will scrap the workpiece.
- Verify that all required outputs (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `package_unit`) are present before submission.
- Use `inspect` to confirm available outputs and remaining resources if uncertainties arise.