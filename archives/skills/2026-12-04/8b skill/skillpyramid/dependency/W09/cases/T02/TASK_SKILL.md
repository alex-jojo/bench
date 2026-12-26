# Product-Luma Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-luma by executing core treatment, assembly, and submission steps using the required tools.

## Possible Strategies
1. Execute core treatment using `treat_core` to generate `output:treat_core`
2. Perform unit assembly using `assemble_unit` to generate `output:assemble_unit`
3. Verify both outputs are available via inspection
4. Submit the completed product using `finish_work_order`

## Retrieved Lessons
- **Core Treatment**: `treat_core` is foundational for product-luma (from `dependency-w09-r05`)
- **Assembly Requirement**: `assemble_unit` is explicitly required for product-luma acceptance (from `dependency-w09-r05`)
- **Submission Tool**: `finish_work_order` is valid for product targets when required outputs are available

## Execution Checklist
- **Step 1**: Run `treat_core` to produce `output:treat_core` (1 work unit)
- **Step 2**: Run `assemble_unit` to produce `output:assemble_unit` (1 work unit)
- **Step 3**: Use `inspect` to confirm both `output:treat_core` and `output:assemble_unit` are available
- **Step 4**: Submit via `finish_work_order` when all required outputs are confirmed

## Cautions
- Ensure no missing prerequisites for `treat_core` or `assemble_unit`
- Verify inspection confirms both outputs before submission
- Work units are limited (2 used in this workflow)
- Submission must occur after all required outputs are available
- Do not execute redundant operations (single-use constraint)
- Monitor remaining calls (32 available)

Current observations and environment feedback always override this skill.