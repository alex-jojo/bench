---
name: dependency-cu02-cu02-r04
description: |
  Font Installation with Reused Core Prerequisite Sequence
---

# Font Installation with Reused Core Prerequisite Sequence  

## Purpose  
Install font component by reusing the validated runtime → glyph → font → text → layout dependency sequence as a foundational prerequisite.  

## When to Use  
When installing font requires confirmation that the core prerequisite sequence (runtime, glyph, font, text, layout) is already satisfied through prior installation.  

## Inputs / Expected Context  
- Starting stock with no pre-installed components (`starting_stock` empty)  
- No existing outputs in `available_outputs` for runtime, glyph, font, text, or layout  

## Workflow  
[reuse skill: core-installation-prerequisites | when: installing font | provides: runtime → glyph → font → text → layout sequence]  
Verify `font_ready` is present in `available_outputs` after core sequence completion  

## Verification  
Confirm `font_ready` is present in `available_outputs` (core sequence validation is inherited from reused skill)  

## Constraints / Guardrails  
- Must complete core sequence through reuse reference before attempting font installation  
- Direct reinstallation of core sequence components will void the image  
- PDF installation dependencies (layout, raster) remain untested and require separate validation  

## Output  
`font_ready` with core prerequisite sequence (`runtime_ready`, `glyph_ready`, `text_ready`, `layout_ready`) already confirmed by reused skill
