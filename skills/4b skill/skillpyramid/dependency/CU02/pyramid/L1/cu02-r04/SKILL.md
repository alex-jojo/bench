---
name: dependency-cu02-cu02-r04
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory confirms that installing the `font_ready` component is necessary for the required output, but installing unrelated components (e.g., `pdf_ready`) without valid prerequisites leads to task failure. The system rules prohibit installing components with missing dependencies or when the required output is already achieved.  

**Observed Conditions:**  
- `font_ready` was successfully installed (step 2), fulfilling the required output.  
- Installing `pdf_ready` (step 4) failed due to a missing prerequisite, voiding the image and ending the order.  
- `runtime_ready` was pre-existing, but no other components were required for the task.  

**Untested Possibility vs. Evidence:**  
- **Untested:** Could installing `pdf_ready` be valid if prerequisites are met?  
- **Evidence Rules Out:** Installing `pdf_ready` without prerequisites (as done here) is invalid, as it voids the image and ends the order.  

**Alternative Explanations:**  
- The failure might stem from a misalignment between the task’s required output (`font_ready`) and the system’s validation logic for `pdf_ready`.  
- The user’s attempt to install `pdf_ready` after achieving `font_ready` was unnecessary and violated the "install only missing components" rule.  

**Supported Rule:**  
Install only components required for the `required_output` (`font_ready`). Submit immediately once the required output is achieved, avoiding redundant or invalid installations.

# Dependency-Cu02-Cu02-R04

## Purpose
A provisional skill that delegates component installation to a structured dependency sequence while ensuring only required outputs are installed.

## When to Use
When a work order requires installing components in a dependency-ordered sequence to achieve a specific output, but only the minimal necessary components should be installed.

## Inputs / Expected Context
- Starting stock with pre-installed components (e.g., `runtime_ready`)
- Required output to achieve (e.g., `font_ready`)
- Available outputs from previous installations

## Workflow
[reuse skill: installation-sequence-with-dependency-constraints | when: required_output is font_ready | provides: dependency-ordered installation sequence]

## Verification
- `font_ready` must be present in available_outputs
- No unnecessary components (e.g., `pdf_ready`) should be installed
- The installation sequence must follow dependency constraints without voiding the image

## Constraints / Guardrails
- Only install components required for the `required_output`
- Cannot install a component already ready
- Cannot install a component with missing prerequisites
- Single-use installation prevents irreversible image voiding

## Output
A completed installation sequence that produces the required output (`font_ready`) without installing redundant or invalid components.
