---
name: state-prediction-r01-h10
description: |
  Skill: Button Effects and Relationship Classification with Reuse
---

### Skill: Button Effects and Relationship Classification with Reuse

**Purpose**  
Applies button-specific track modifications and classifies pre-press relationships using a reusable connectivity checker.

**When to Use**  
- When determining the effect of a button press on track configuration  
- When classifying relationships (direct/indirect/disconnected) pre-press  

**Inputs / Expected Context**  
- Current track configuration (e.g., ["AB", "AC", "CD", "DE"])  
- Inspection pair (e.g., AB, CD, BE)  
- Button identifier (K1, K2, K3)  

**Workflow**  
1. **Classify Pre-Press Relationship**:  
   [reuse skill: track-presence-and-connectivity-checker | when: pre-press analysis | provides: direct/indirect/disconnected classification]  
2. **Apply Button Effect**:  
   - `K1`: Remove AB  
   - `K2`: Add CD  
   - `K3`: Remove BE  
3. **Update Track Map**:  
   Modify the track configuration based on the applied button effect.  

**Verification**  
- Confirm the classification matches the current map state and connectivity rules.  
- Validate that button effects toggle tracks as specified in the rule table.  

**Constraints / Guardrails**  
- Requires accurate track configuration input.  
- Cannot infer connectivity without explicit track data.  
- Assumes tracks are undirected (AB = BA).  

**Output**  
- Updated track configuration after the button press.  
- Pre-press relationship classification (direct/indirect/disconnected).
