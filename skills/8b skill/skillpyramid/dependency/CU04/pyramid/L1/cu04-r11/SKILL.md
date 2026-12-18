---
name: dependency-cu04-cu04-r11
description: |
  Installs preview_ready with reusable runtime/glyph prerequisites
---

### Provisional Skill: Preview Installation Sequence  
**Supported Rules:**  
- To achieve `preview_ready`, install `runtime_ready`, `glyph_ready`, `screen_ready`, and `preview_ready` in sequence, followed by `submit_installation`.  
- Each installation step must be executed only once, as repeated installations void the image.  
- The required output (`preview_ready`) is finalized after installing all prerequisite components (observed in the trajectory).  

**Observations Establish:**  
- The trajectory successfully delivers `preview_ready` by installing `runtime`, `glyph`, `screen`, and `preview` in order, with no irreversible failures.  
- The submission is accepted, confirming the sequence meets the target.  

**Unresolved Cases:**  
- **Alternative Dependencies:** The evidence does not confirm whether `runtime`, `glyph`, or `screen` are prerequisites for `preview`. The observed sequence may reflect a valid dependency chain or coincidental order.  
- **Redundant Installations:** Installing non-`preview` components (e.g., `runtime`, `glyph`) may not be strictly necessary for `preview_ready`, but the trajectory includes them. Other sequences might achieve the goal with fewer steps.  
- **Work Unit Constraints:** The example uses 4 installation steps and 1 submission, costing 5 calls. Alternative paths with fewer steps (e.g., skipping non-essential components) could exist but are untested.  

**Untested Possibility:**  
- A direct installation of `preview_ready` without intermediate components might work, but the trajectory does not test this.  

**Evidence Rules Out:**  
- Installing `preview_ready` before `runtime`, `glyph`, or `screen` would void the image (per the "single-use" rule).  
- Reinstalling a component (e.g., `runtime`) after it is already ready would end the order.  

**Note:** This skill applies to the observed instance but cannot generalize to all cases. Alternative sequences or dependencies may exist.

## Workflow
1. [reuse skill: install-runtime-glyph | when: font_ready prerequisites | provides: runtime and glyph]
2. Install `screen_ready` using install_screen tool.
3. Install `preview_ready` using install_preview tool.
4. Submit installation with submit_installation.

## Verification
Confirm `runtime_ready`, `glyph_ready`, `screen_ready`, and `preview_ready` are present in available_outputs.

## Constraints / Guardrails
- Must install runtime and glyph via the reusable sequence before screen and preview.
- Installing screen or preview without prerequisites voids the image.
- Only install if all prerequisites are met to avoid voiding the image.
