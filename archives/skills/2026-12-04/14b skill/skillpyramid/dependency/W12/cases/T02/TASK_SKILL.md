# Tuning-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Production-assembly task to generate output:tune_unit using the fewest calls and work units, leveraging pre-present activated joint output and inferred dependencies from retrieved skills.

## Possible Strategies
Follow the core-assembly sequence from dependency-w12-r05 (form_core → assemble_unit → activate_joint → shape_joint → calibrate_bench → tune_unit), while verifying if direct execution of tune_unit is possible based on dependency-w12-r15.

## Retrieved Lessons
- **dependency-w12-r15** ("Tuning-Station Output Production"): tune_unit may require untested prerequisites beyond assemble_unit and shape_joint.
- **dependency-w12-r05** ("Core-Assembly Sequence for Product-orion"): tune_unit is part of a sequential chain requiring form_core, assemble_unit, shape_joint, and calibrate_bench.
- **dependency-w12-r04** ("Shaped Joint Production Dependency"): shape_joint requires output:activate_joint as a prerequisite.

## Execution Checklist
1. **Verify Prerequisites**: 
   - Confirm output:activate_joint is available (already present in starting_stock).
   - Ensure form_core, assemble_unit, shape_joint, and calibrate_bench are completed in sequence.
2. **Execute Core-Assembly Sequence**:
   - Run `form_core` (requires no inputs, produces output:form_core and output:treat_core).
   - Run `assemble_unit` (requires no inputs, produces output:assemble_unit).
   - Run `shape_joint` (requires output:activate_joint, produces output:shape_joint).
   - Run `calibrate_bench` (produces output:calibrate_bench).
3. **Execute tune_unit**:
   - Run `tune_unit` (requires output:assemble_unit, output:shape_joint, and output:calibrate_bench, produces output:tune_unit).
4. **Submit**:
   - Use `finish_work_order` to submit the completed workpiece.

## Cautions
- Assumes no hidden prerequisites for `tune_unit` beyond those in the core-assembly sequence. If `tune_unit` fails, investigate untested dependencies (e.g., recalibration, resource constraints).
- Repeating completed operations (e.g., `form_core`) will scrap the workpiece.
- Environment feedback must confirm if `tune_unit` can be executed directly without the full core-assembly sequence.

Current observations and environment feedback always override this skill.