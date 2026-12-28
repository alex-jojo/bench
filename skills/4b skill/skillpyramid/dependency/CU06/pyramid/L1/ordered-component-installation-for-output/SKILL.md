---
name: ordered-component-installation-for-output
description: |
  A high-level skill for systematically installing prerequisite components in sequence to achieve a required output, following dependency rules and single-use constraints.
---

# Ordered Component Installation for Output

## Purpose
A procedural framework for installing components in a specified sequence to fulfill a target output, respecting dependency chains and installation constraints.

## When to Use
When a required output depends on a chain of prerequisite components that must be installed in a specific order.

## Inputs / Expected Context
- A target output (e.g., export_ready, font_ready)
- A list of prerequisite components (e.g., runtime, glyph, font)
- Available outputs from the current image
- Work unit constraints and remaining calls

## Workflow
1. **Identify Required Output**: Confirm the target output to be achieved.
2. **Determine Prerequisite Sequence**: Establish the ordered list of components needed to satisfy the target output.
3. **Install Components Sequentially**: 
   - Install each component in the determined order
   - Validate component readiness after each installation
   - Avoid reinstalling already-ready components
4. **Submit When Ready**: 
   - Confirm all required components are installed
   - Ensure the target output is produced
   - Submit the work order only when all requested outputs are fulfilled

## Verification
- Check that all components in the sequence are installed and available in available_outputs
- Confirm the target output is present in available_outputs
- Verify that no components were reinstalled or installed with missing prerequisites

## Constraints / Guardrails
- **Single-Use Installation**: No component may be reinstalled or installed with missing prerequisites
- **Dependency Chain**: Components must be installed in the specified order; skipping or reordering may void the image
- **Work Unit Management**: Install only components that require work units (avoid unnecessary installations)
- **Submission Validation**: Submit only when all requested outputs are explicitly installed and ready

## Output
A completed work order with the target output achieved through sequential component installation, respecting all dependency rules and constraints.
