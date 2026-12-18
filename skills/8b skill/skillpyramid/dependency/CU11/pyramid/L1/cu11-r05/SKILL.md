---
name: dependency-cu11-cu11-r05
description: |
  Installs foundational components required for glyph readiness through a standardized sequence
---

### Provisional Skill: Glyph Installation Prerequisite  
**Supported Rule**: Installing the `runtime` component is a prerequisite for installing the `glyph` component in this instance.  
**Applicability**: This rule applies specifically to the scenario where the target output is `glyph_ready` and the starting state has no pre-installed components. The observed trajectory shows that `runtime_ready` must be installed before `glyph_ready` can be successfully produced.  

**Observations**:  
- **Step 1**: Installing `runtime` produces `runtime_ready`, which is then available for subsequent steps.  
- **Step 3**: Installing `glyph` succeeds only after `runtime` is already installed, indicating a dependency.  
- **Outcome**: The task succeeds when `runtime` and `glyph` are installed in sequence, confirming the dependency in this case.  

**Unresolved Cases**:  
- **Alternative Explanation**: The `glyph` installation might not inherently require `runtime`, but the observed sequence coincidentally installed `runtime` first. This possibility remains untested without further evidence.  
- **Generalization Risk**: This dependency may not hold in other workflows with different starting conditions or component interactions.  

**Rule Scope**: This skill is **not** a universal rule but a context-specific observation from the provided trajectory. It highlights the importance of checking dependencies (e.g., via `inspect`) before installing components.

## Purpose
Installs foundational components required for glyph readiness through a standardized sequence.

## When to Use
- When requiring runtime, glyph, and font as prerequisites for higher-level outputs
- When starting with empty starting_stock or needing to reset component state

## Inputs / Expected Context
- Available work units (minimum 3 units required)
- No pre-installed components in starting_stock
- Legal installation order constraints must be respected

## Workflow
1. [reuse skill: install-runtime-glyph-font-sequence | when: foundation required | provides: sequential prerequisites]

## Verification
- Confirm runtime_ready, glyph_ready, and font_ready in available_outputs
- Ensure no image voiding through sequential installation
- Validate work unit consumption (3 units used)

## Constraints / Guardrails
- Must install in exact sequence (runtime → glyph → font)
- Missing any component voids the image
- Each installation consumes 1 work unit
- Cannot install components out of sequence
- Requires 3 work units minimum

## Output
Available_outputs containing runtime_ready, glyph_ready, and font_ready
