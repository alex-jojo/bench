# Product Delivery Workflow with Prerequisites

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Sequential manufacturing to deliver a qualified product when starting stock includes treated core, formed core, and activated joint outputs.

## Possible Strategies
1. Confirm available outputs via inspect
2. Execute missing prerequisite steps in sequence: shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit
3. Submit via deliver when all acceptance criteria are met

## Retrieved Lessons
- From sequential-manufacturing-workflow-with-prerequisites: Ordered steps with prerequisites ensure no irreversible failures
- From dependency-w07-r04: Direct shaping is possible with pre-activated joint
- From dependency-w07-r09: Delivery requires completing form_core, shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit sequence

## Execution Checklist
1. [Inspect] Verify available_outputs contains:
   - output:treat_core
   - output:form_core
   - output:activate_joint

2. [Shape Joint] Execute shape_joint to produce output:shape_joint (requires output:activate_joint)

3. [Assemble Unit] Execute assemble_unit to produce output:assemble_unit (requires output:treat_core, output:form_core, output:activate_joint, output:shape_joint)

4. [Calibrate Bench] Execute calibrate_bench to produce output:calibrate_bench

5. [Tune Unit] Execute tune_unit to produce output:tune_unit

6. [Package Unit] Execute package_unit to produce output:package_unit

7. [Deliver] Submit via deliver tool when all required outputs are present

## Cautions
- Processing steps are single-use and irreversible
- Must avoid repeating completed operations (e.g., form_core or treat_core)
- Delivery requires all outputs in acceptance rule (shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit)
- Work units and calls are limited resources (24 units, 32 calls available)

Current observations and environment feedback always override this skill.