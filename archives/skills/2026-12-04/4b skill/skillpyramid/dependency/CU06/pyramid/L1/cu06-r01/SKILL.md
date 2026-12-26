---
name: dependency-cu06-cu06-r01
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that the **Export component** (`export_ready`) must be installed **after** a sequence of prior installations (`runtime`, `glyph`, `font`, `text`, `layout`, `pdf`). This sequence is necessary for the Export component to be valid, even though the required output (`export_ready`) is explicitly stated. The skill highlights that **dependencies between components are implicitly enforced** through the order of installations, despite the common instruction to install only the necessary components for the required output.  

**Observed Conditions:**  
- The Export component is installed **last** in the sequence, with all prior components (`runtime`, `glyph`, `font`, `text`, `layout`, `pdf`) already available.  
- The submission is successful (`publication_accepted`), confirming that `export_ready` is achieved.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could the Export component be installed **independently** (without prior installations)? The trajectory does not test this scenario.  
- **Ruled Out:** The Export component **cannot be installed without** the prior components, as the trajectory shows that all prior installations are required for the Export to be valid.  

**Alternative Explanations:**  
- The sequence of installations may be a result of **system constraints** (e.g., dependency chains not explicitly stated in the rules).  
- The order could be a **suboptimal path** (e.g., installing unnecessary components) but still valid due to the single-use installation rule.  

**Key Rule:**  
The trajectory confirms that **installation order matters** for component validity, even when the required output is explicitly stated. This overrides the instruction to install only the necessary components, implying hidden dependencies.

# Provisional Skill

## Purpose
Ensure the Export component is installed only after a validated sequence of prerequisite installations.

## When to Use
When installing the Export component (`export_ready`) and verifying its validity through a required installation sequence.

## Inputs / Expected Context
- No direct inputs; relies on system state and installation tools.
- Starting stock includes `runtime_ready` (as per common instructions).

## Workflow
1. [reuse skill: prerequisite-installation-sequence | when: initial setup | provides: sequence_complete]
2. [reuse skill: install_export | when: after sequence | provides: export_ready]

## Verification
- Confirm all six components (runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready) are installed in sequence.
- Validate that higher-level components (e.g., export_ready) can be installed successfully after this sequence.

## Constraints / Guardrails
- Must be executed in strict order; skipping any step voids the image.
- Single-use installations; reinstallation of already ready components is invalid.
- Cannot be used independently of the components it prepares for (export_ready, pdf_ready, etc.).

## Output
A validated sequence of installations enabling the installation of dependent components like export_ready and pdf_ready.
