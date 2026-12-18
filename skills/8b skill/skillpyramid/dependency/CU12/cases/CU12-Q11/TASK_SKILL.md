# Install Preview and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components in prerequisite order to deliver a workstation with both ready for use, while avoiding image voidance through proper dependency management.

## Possible Strategies
1. Verify missing components using `inspect`
2. Install Preview first as it's a prerequisite for Print
3. Install Print after confirming Preview is ready
4. Submit when both outputs are available

## Retrieved Lessons
- **Print dependency**: Print requires Preview component (dependency-cu12-cu12-r14)
- **Preview sequence**: Requires glyph foundation and sequential installation (dependency-cu12-cu12-r11)
- **Work unit management**: Limited to 11 units (dependency-cu12-cu12-r15)
- **Prerequisite validation**: Must confirm all dependencies before installation (dependency-cu12-cu12-r19)

## Execution Checklist
1. **Initial Inspection**:  
   Use `inspect` to confirm:  
   - `glyph_ready`, `runtime_ready`, `font_ready`, `text_ready` are available (starting_stock)  
   - `preview_ready` and `print_ready` are not in `available_outputs`

2. **Install Preview**:  
   Execute `install_preview` to produce `preview_ready`  
   *Requires*:  
   - `glyph_ready` (already available)  
   - `runtime_ready` (already available)  
   - `font_ready` (already available)  
   - `text_ready` (already available)  

3. **Install Print**:  
   Execute `install_print` to produce `print_ready`  
   *Requires*:  
   - `preview_ready` (newly created)  
   - `glyph_ready` (already available)  

4. **Final Submission**:  
   Execute `submit_installation` when:  
   - `preview_ready` and `print_ready` are in `available_outputs`  
   - Remaining work units ≥ 9 (11 - 2 installations)  
   - No prerequisite voids occurred  

## Cautions
- **No duplicate installations**: Reinstalling components voids the image  
- **Prerequisite validation**: Installing Print without Preview or Glyph voids the image  
- **Work unit limits**: 11 units available for 2 installations and 1 submission  
- **Dependency order**: Must install Preview before Print  
- **Image voidance**: Any missing prerequisites permanently ends the order  

Current observations and environment feedback always override this skill.