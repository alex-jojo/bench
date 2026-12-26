---
name: product-assembly-workflow-pattern
description: |
  A structured sequence of tool usage for manufacturing qualified products through defined workflow stages, ensuring all required outputs are generated in a defined order.
---

# Product Assembly Workflow Pattern

## Purpose
A high-level pattern for orchestrating sequential tool-based processing to produce qualified products through defined workflow stages.

## When to Use
When a work order requires assembling a product through a series of tool-based transformations, including core treatment, forming, assembly, joint shaping, calibration, tuning, and packaging.

## Inputs / Expected Context
- Starting stock containing pre-supplied outputs (e.g., treated core, activated joint)
- Acceptance rules specifying required outputs for product qualification
- Available tools for core treatment, forming, assembly, joint shaping, calibration, tuning, and packaging

## Workflow
1. **Core Preparation**: Use `treat_core` to process the core (requires `treated_core` from starting stock)
2. **Core Formation**: Apply `form_core` to generate the formed core output
3. **Unit Assembly**: Execute `assemble_unit` to create the assembly-station output
4. **Joint Shaping**: Run `shape_joint` after activating the joint (`activate_joint` from starting stock)
5. **Bench Calibration**: Perform `calibrate_bench` to produce the calibrated fixture output
6. **Unit Tuning**: Use `tune_unit` to achieve the tuning-station output
7. **Final Packaging**: Complete `package_unit` to generate the packaging-station output
8. **Delivery Submission**: Use `deliver` to submit the fully assembled product when all required outputs are present

## Verification
- All required outputs from the acceptance rules must be present in `available_outputs`
- The sequence of processing steps must be completed in order
- The final `deliver` action must succeed after all outputs are generated

## Constraints / Guardrails
- Each step depends on the successful completion of the previous step
- No irreversible failures should occur during processing
- The starting stock must contain necessary pre-supplied outputs
- The sequence must follow the defined order of tool usage

## Output
A qualified product produced through the sequential application of core treatment, forming, assembly, joint shaping, calibration, tuning, and packaging processes.
