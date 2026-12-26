# Product-Luma Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing Assembly of product-luma with sequential core/joint processing, unit assembly, tuning, and packaging.

## Possible Strategies
Follow the core/joint processing sequence from retrieved skills, then execute assembly, tuning, and packaging steps in order while reusing the pre-existing treated core output.

## Retrieved Lessons
- **dependency-w04-r05** confirms the required sequence: core processing (already complete) → joint activation/shaping → unit assembly → tuning → packaging.
- **product-assembly-workflow** establishes the general manufacturing stage sequence with explicit dependencies between steps.
- **dependency-w04-r10** validates that activate_joint and shape_joint are required prerequisites for assembly when starting stock lacks these outputs.

## Execution Checklist
1. **Verify Starting Stock**  
   Confirm `output:treat_core` is present (already indicated in initial observation).

2. **Joint Processing**  
   Execute `shape_joint` (requires `output:shape_joint`)  
   Execute `activate_joint` (requires `output:activate_joint`)

3. **Unit Assembly**  
   Run `assemble_unit` (requires all prior outputs: `treat_core`, `shape_joint`, `activate_joint`)

4. **Tuning**  
   Execute `tune_unit` (requires `output:tune_unit`)

5. **Packaging**  
   Run `package_unit` (requires `output:package_unit`)

6. **Submission**  
   Use `finish_work_order` when all required outputs are complete (product-luma acceptance rule satisfied)

## Cautions
- Repeating any operation (e.g., re-running `treat_core`) will permanently scrap the workpiece.
- Ensure sufficient work_units (24 available) for all required steps.
- Verify output dependencies before proceeding (e.g., `assemble_unit` requires both joint and core outputs).
- The order of operations matters for acceptance rules - defer packaging until all prerequisites are complete.

Current observations and environment feedback always override this skill.