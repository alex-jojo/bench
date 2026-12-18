---
name: dependency-cu03-cu03-r20
description: |
  Installs text components with prerequisite validation via shared atomic skill
---

### Text Component Installation with Prerequisite Validation

**Purpose**  
Installs the text-related components (`glyph`, `font`, `text`) in sequence while validating prerequisites using the shared atomic installation pattern.

**When to Use**  
Use this skill when installing the `text_ready` output through the `glyph_ready` → `font_ready` → `text_ready` dependency chain. It assumes `runtime_ready` is pre-installed and applies to workflows requiring text installation with strict prerequisite validation.

**Inputs / Expected Context**  
- `available_outputs`: Must include `runtime_ready` from starting_stock or prior installations.  
- `install_tools`: The sequence `install_glyph`, `install_font`, `install_text` must be available.  
- `required_output`: Final target `text_ready` produced after sequential installations.  

**Workflow**  
1. **Glyph Installation**  
   [reuse skill: component-installation-prerequisite-validation | when: install_glyph | provides: glyph_ready]  
   Validate `glyph_ready` prerequisites using inspect. Install `glyph` if all dependencies are met.  

2. **Font Installation**  
   [reuse skill: component-installation-prerequisite-validation | when: install_font | provides: font_ready]  
   Validate `font_ready` prerequisites using inspect. Install `font` after confirming `glyph_ready` is available.  

3. **Text Installation**  
   [reuse skill: component-installation-prerequisite-validation | when: install_text | provides: text_ready]  
   Validate `text_ready` prerequisites using inspect. Install `text` only after `font_ready` is confirmed.  

**Verification**  
- Confirm `text_ready` appears in `available_outputs` after all three installations.  
- Ensure no prerequisite violations occurred during any step (e.g., installing `screen_ready` mid-process would void the image).  

**Constraints / Guardrails**  
- **Single-Use Rule**: Any prerequisite failure during installation voids the image.  
- **No Redundant Installations**: Only install components explicitly required for `text_ready`.  
- **Precondition**: `runtime_ready` must be pre-installed; this skill does not handle runtime dependencies.  

**Output**  
- The final `text_ready` output produced through the validated installation chain.  
- A valid `available_outputs` list with no missing_processing_prerequisite errors.
