---
name: component-installation-dependency-management
description: |
  Manage component installation sequences with prerequisite dependency chains
---

# Component Installation Dependency Management

## Purpose
Provide a general framework for installing components in a sequence that respects prerequisite dependencies to achieve a target output.

## When to Use
When installing components that require specific prerequisites to be met in a particular order, especially when the target output depends on a chain of dependent components.

## Inputs / Expected Context
- Required output (e.g., export_ready, font_ready, layout_ready)
- Starting stock with pre-installed components (if any)
- Available work units and remaining calls

## Workflow
1. Inspect available outputs to identify missing prerequisites
2. Install components in an order that satisfies all dependencies for the target output
3. Verify each installation step by confirming the component is ready in available_outputs
4. Submit installation only when all required outputs for the target are explicitly present in available_outputs

## Verification
Confirm that the target output is listed in available_outputs and no irreversible failures occurred during installation.

## Constraints / Guardrails
- Never install a component with unmet prerequisites (will void the image)
- Submit only when all required outputs are explicitly ready
- Avoid redundant installations that do not contribute to the target output
- Reuse existing outputs when possible to minimize calls

## Output
A work image with the target output (e.g., export_ready, font_ready) successfully installed following all prerequisite dependencies.
