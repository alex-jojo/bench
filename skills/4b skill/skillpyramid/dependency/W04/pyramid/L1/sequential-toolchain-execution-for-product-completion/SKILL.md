---
name: sequential-toolchain-execution-for-product-completion
description: |
  High-level guidance for composing toolchain workflows that execute processing steps in defined order to meet product acceptance criteria.
---

# Sequential Toolchain Execution for Product Completion

## Purpose
Provide a structured framework for executing toolchain workflows in defined order to generate product outputs, leveraging starting stock and validating intermediate steps.

## When to Use
For tasks requiring sequential execution of toolchain steps to produce product outputs, ensuring all required outputs are met through dependency validation.

## Inputs / Expected Context
- Starting stock with pre-existing outputs
- Product acceptance rules (target outputs)
- Toolchain dependency graph (required order of operations)
- Available tools and their output specifications

## Workflow
1. **Initialize**: Use starting stock outputs as prerequisites for the first tool in the chain.
2. **Execute**: Perform toolchain steps in required order (e.g., `treat_core` → `form_core` → ...).
3. **Validate**: Confirm intermediate outputs are available via `inspect` after each step.
4. **Complete**: Submit product when all acceptance rule outputs are met (e.g., `finish_work_order` or `deliver`).

## Verification
- All required outputs from acceptance rules are present in `available_outputs`.
- Toolchain steps are executed in the correct order without missing prerequisites.
- `inspect` confirms availability of intermediate outputs at each step.

## Constraints / Guardrails
- Toolchain steps must follow dependency rules (e.g., `form_core` requires `treat_core`).
- Missing prerequisites permanently end the work order.
- Starting stock outputs cannot be modified during processing.
- Independent operations may be reordered but must not interfere with core toolchain sequence.

## Output
Successful completion of product target via validated toolchain execution.
