---
name: state-transition-patterns-glyphs
description: |
  Unified framework for glyph-based state transitions across grid-based systems
---

### Skill: State-Transition Patterns for Glyphs g1, g2, and g3  

#### **Purpose**  
Provides a generalized model for handling state transitions triggered by glyph-based clicks, abstracting common mechanics while preserving glyph-specific rules.  

#### **When to Use**  
When implementing or analyzing state transitions in grid-based systems with glyphs (g1, g2, g3) that influence cell states and neighbor interactions.  

#### **Inputs / Expected Context**  
- Grid layout with cells labeled by glyphs (g1, g2, g3).  
- Current state of each cell (0 or 1).  
- Clicked cell's glyph and value (0 or 1).  
- Neighbor relationships based on grid position.  

#### **Workflow**  
1. **Identify the glyph** of the clicked cell.  
2. **Check the clicked cell's value** (0 or 1).  
3. **Apply the glyph-specific rule**:  
   - **g1**:  
     - If clicked=1 → Flip the cell and its **down neighbor** (if exists).  
     - If clicked=0 → Flip the cell and its **up neighbor** (if exists).  
   - **g2**:  
     - Always flip the cell (0 → 1 or 1 → 0).  
     - No neighbor effects.  
   - **g3**:  
     - If clicked=1 → Flip the cell and its **right neighbor** (if exists).  
     - If clicked=0 → Flip the cell only.  
4. **Clip at boundaries** (e.g., no up/down neighbors for top/bottom rows).  
5. **Apply changes simultaneously** using the original board state.  

#### **Verification**  
- Confirm consistency with observed transitions in all lower-level skills.  
- Validate that neighbor interactions align with glyph-specific rules.  
- Ensure boundary conditions (edges/corners) are handled correctly.  

#### **Constraints / Guardrails**  
- Rules apply independently of the goal state.  
- Neighbor effects are defined per glyph and cell value.  
- Boundary conditions must be explicitly handled (e.g., no neighbors beyond grid limits).  

#### **Output**  
A generalized framework for state transitions involving glyphs, enabling implementation of specific glyph rules in lower-level skills.
