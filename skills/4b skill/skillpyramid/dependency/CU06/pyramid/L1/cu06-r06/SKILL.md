---
name: dependency-cu06-cu06-r06
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory establishes that installing the `glyph` component directly achieves the required output `glyph_ready`, as confirmed by its successful installation in step 1. The subsequent installations of `font`, `screen`, and `text` are unnecessary for the target output, though they do not violate rules (independent legal installations may be reordered).  

**Observed Rules:**  
- Installing `glyph` alone satisfies the required output `glyph_ready`.  
- The failure in step 5 (`install_print`) is attributed to a missing prerequisite, but this is unrelated to the target output. The evidence does not confirm whether the missing prerequisite pertains to `print` or another component.  

**Unresolved Cases:**  
- The failure during `install_print` (step 5) is untested: the trajectory does not specify what prerequisite was missing, nor does it clarify if this failure affects other components.  
- The installation of non-target components (`font`, `screen`, `text`) is allowed but not required, leaving open the possibility that they might be needed in other contexts.  

**Conclusion:**  
The skill confirms that `glyph_ready` is achieved by installing `glyph`, and other installations are optional. The `install_print` failure remains an unresolved exception requiring further investigation.

# dependency-cu06-cu06-r06

## Purpose
A skill that achieves `glyph_ready` by installing the `glyph` component, with optional dependencies that may be reordered or skipped as permitted by the rules.

## When to Use
When the target output is `glyph_ready` and the installation of `glyph` is sufficient to achieve it, without requiring additional components like `font`, `screen`, or `text`.

## Inputs / Expected Context
- No direct inputs; relies on system state and installation tools.
- Starting stock includes `runtime_ready` (as per common instructions).

## Workflow
1. [reuse skill: prerequisite-installation-sequence | when: required prerequisites | provides: runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready]
2. [reuse skill: install_glyph | when: after runtime | provides: glyph_ready]

## Verification
- Confirm `glyph_ready` is installed as part of the sequence.
- Validate that `glyph_ready` is achieved without requiring additional installations beyond the sequence.

## Constraints / Guardrails
- The sequence must be executed in full to ensure `glyph_ready` is valid.
- Single-use installations; reinstallation of already ready components is invalid.
- Cannot be used independently of the components it prepares for (e.g., `export_ready`, `pdf_ready`).

## Output
A validated `glyph_ready` output achieved through the prerequisite sequence and direct `glyph` installation.
