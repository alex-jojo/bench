---
name: dependency-cu02-cu02-r20
description: |
  **Provisional Skill:** Delegates structured component installation sequence to shared dependency management skill for text_ready output.
---

# Provisional Skill: Text Ready Installation

## Purpose
Delegates structured component installation sequence to shared dependency management skill to achieve text_ready output.

## When to Use
When a work order requires installing components in dependency-ordered sequence to produce text_ready.

## Inputs / Expected Context
- Starting stock with pre-installed components (e.g., runtime_ready)
- Required output: text_ready
- Available outputs from previous installations

## Workflow
[reuse skill: installation-sequence-with-dependency-constraints | when: text_ready | provides: installation sequence up to text_ready]

## Verification
- text_ready must be present in available_outputs
- All prerequisite components installed in order
- No component installed without its prerequisite

## Constraints / Guardrails
- Components must be installed in the specified order up to text_ready
- Cannot install a component already ready
- Cannot install a component with missing prerequisites
- Single-use installation prevents irreversible image voiding

## Output
A completed installation sequence producing text_ready through dependency-ordered component installation.
