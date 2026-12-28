---
name: dependency-cu10-cu10-r02
description: |
  **Provisional Skill:**
---

A skill that leverages the installation-sequence-pattern to handle component installation dependencies, ensuring prerequisites are met before installing target outputs like export_ready.

# Sequential Component Installation with Dependency Checks

## Purpose
A standardized workflow for installing components in the correct sequence to achieve target outputs, with explicit dependency checks using the installation-sequence-pattern.

## When to Use
When components must be installed in a specific order to achieve a target output, and dependencies between components are defined by the system rules.

## Inputs / Expected Context
- Available outputs from the current image
- Target output to achieve
- List of required components in installation order
- Work units available for installation

## Workflow
1. [inspect] Check available outputs to identify installed components
2. [reuse skill: installation-sequence-pattern | when: installing components in sequence | provides: sequential installation with dependency checks]
3. [inspect] Verify that all required components are installed and available
4. [submit_installation] Submit the work image when all target outputs are ready

## Verification
- All required components must be present in available_outputs
- No installation steps were voided due to missing prerequisites
- The target output is explicitly present in available_outputs

## Constraints / Guardrails
- Components must be installed in the specified order
- Missing prerequisites void the image and end the order
- Installation of already installed components is invalid
- Submit only when all target outputs are ready

## Output
A work image with all required components installed in the specified sequence, and the target output achieved
