---
name: product-assembly-workflow
description: |
  Standardized sequential processing for product assembly with prerequisite dependencies and fixed step-ordering
---

### Standard Product Assembly Workflow

## Purpose
Provides a generalized framework for assembling products through sequential processing of core preparation, joint activation, assembly, tuning, packaging, and delivery.

## When to Use
For product assembly tasks requiring core preparation (treat_core → form_core), joint activation (activate_joint → shape_joint), assembly (assemble_unit), tuning (tune_unit), packaging (package_unit), and delivery (deliver) in fixed order. Valid when starting stock includes calibrate_bench and treat_core/form_core.

## Inputs / Expected Context
- Starting stock must contain calibrate_bench, treat_core, and form_core
- Available work units and calls sufficient for all required operations
- No conflicting prerequisites or resource constraints

## Workflow
1. **Core Preparation**: Execute treat_core → form_core (core treatment precedes formation)
2. **Joint Activation**: Complete activate_joint → shape_joint (activation precedes shaping)
3. **Tuning**: Perform tune_unit after core/joint processing
4. **Assembly**: Execute assemble_unit requiring form_core, treat_core, and calibrate_bench
5. **Packaging**: Complete package_unit before delivery
6. **Delivery**: Use deliver tool with all intermediate outputs and starting stock

## Verification
Confirm all outputs are available in available_outputs before proceeding to next step. Inspection confirms successful processing and completion of each phase.

## Constraints / Guardrails
- Fixed step-ordering: Core → Joint → Tuning → Assembly → Packaging → Delivery
- Each step requires prior outputs as inputs
- No step may be skipped or reordered
- Starting stock must include calibrate_bench, treat_core, and form_core

## Output
Fully assembled product meeting acceptance criteria through sequential processing of all required operations
