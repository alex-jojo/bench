---
name: install-single-component
description: |
  Installs a single component to achieve its ready state without requiring prior installations.
---

# Install Single Component  

## Purpose  
Provides a standardized way to install a single component to fulfill its ready state, ensuring no unnecessary dependencies or voiding of the image.  

## When to Use  
When a single component (e.g., font, glyph, print, text) needs to be installed to produce its ready state, without requiring prior installations of other components.  

## Inputs / Expected Context  
- The name of the component to install (e.g., `font`, `glyph`, `print`, `text`).  

## Workflow  
1. Use the `install_<component>` tool (e.g., `install_font`, `install_glyph`) to install the specified component.  
2. The installation directly produces the component’s ready state (e.g., `font_ready`, `glyph_ready`).  
3. Submit the work image when the required output is ready, using `submit_installation`.  

## Verification  
- Confirm the component’s ready state is achieved (e.g., `font_ready` is present).  
- Ensure no unnecessary installations (e.g., `runtime`, `glyph`) are performed unless required by the task.  

## Constraints / Guardrails  
- Only install the component explicitly needed for the required output.  
- Avoid installing already-ready components or those with missing prerequisites.  
- Follow the "install only missing components" rule to prevent image voiding.  

## Output  
The specified component’s ready state (e.g., `font_ready`, `glyph_ready`, `print_ready`, `text_ready`) is achieved through a single installation step.
