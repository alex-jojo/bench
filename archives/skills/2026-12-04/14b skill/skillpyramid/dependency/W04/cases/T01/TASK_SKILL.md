# Product-Solis Core-Joint Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing-product-assembly: Produce a qualified product-solis through sequential core processing, joint activation/shaping, unit assembly, and packaging.

## Possible Strategies
Process core components first (form_core, treat_core), then joints (shape_joint, activate_joint), followed by unit assembly (assemble_unit) and packaging (package_unit) to meet product-solis requirements through sequential processing steps.

## Retrieved Lessons
- **core-processing**: Form and treat core as foundational step (provides `output:form_core` and `output:treat_core`)
- **dependency-w04-r04**: Joint activation/shape requires core outputs (`output:form_core` and `output:treat_core`)
- **dependency-w04-r18**: Assemble/package units for final acceptance (requires `output:assemble_unit` and `output:package_unit`)

## Execution Checklist
1. Execute `form_core` to produce `output:form_core` (core-processing step 1)
2. Execute `treat_core` to produce `output:treat_core` (core-processing step 2)
3. Execute `shape_joint` to produce `output:shape_joint` (requires `output:form_core` and `output:treat_core`)
4. Execute `activate_joint` to produce `output:activate_joint` (requires `output:shape_joint`)
5. Execute `assemble_unit` to produce `output:assemble_unit` (requires `output:activate_joint`)
6. Execute `package_unit` to produce `output:package_unit` (requires `output:assemble_unit`)
7. Use `inspect` to confirm all required outputs are present in available_outputs
8. Submit via `finish_work_order` for product-solis acceptance

## Cautions
- Strict order dependency between core processing and joint operations (repeating steps will scrap workpiece)
- Single-use processing requires careful resource tracking (24 work units available, 32 calls allowed)
- Inspection must confirm all required outputs before submission (product-solis requires all outputs from core-processing, joints, and unit assembly)
- Do not assume `output:treat_core` availability after core-processing (must verify through inspection)
- Cannot reorder steps: core-processing → joints → unit assembly → packaging

Current observations and environment feedback always override this skill.