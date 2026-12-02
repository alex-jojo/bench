---
name: state-prediction-tk01-h11
description: |
  Skill: Valve Behavior Based on Comparison States with Reused Adjustment Logic
---

### Skill: Valve Behavior Based on Comparison States with Reused Adjustment Logic

**Purpose**  
Predict tank level changes when valves are opened by leveraging standardized comparison-based adjustments for V1 and V3, while retaining unresolved V2 behavior analysis.

**When to Use**  
When predicting tank level changes for valves V1, V2, or V3, using comparison states between connected tanks. Reuse standardized adjustment logic for V1 and V3.

**Inputs / Expected Context**  
- Current levels of connected tanks (A/B for V1, B/C for V2, C/D for V3).  
- The valve being opened (V1, V2, or V3).  

**Workflow**  
1. **For V1 (A and B):**  
   [reuse skill: valve-comparison-adjustment | when: V1 is opened | provides: standardized LOW/EQUAL/HIGH adjustments]  
2. **For V3 (C and D):**  
   [reuse skill: valve-comparison-adjustment | when: V3 is opened | provides: standardized LOW/EQUAL/HIGH adjustments]  
3. **For V2 (B and C):**  
   - Retain unresolved analysis due to conflicting data (e.g., step 4 and 5 show D changes without direct V2 influence).  

**Verification**  
- Confirm V1 and V3 adjustments match the reused logic.  
- Validate V2 behavior against observed anomalies (e.g., step 4's B=6, D=4 without C change).  

**Constraints / Guardrails**  
- Only the specified valve is active; other valves remain inactive.  
- Adjustments apply simultaneously to connected tanks.  
- No tank level can fall below zero.  

**Output**  
- Updated levels for all tanks after valve operation, with V2 behavior noted as unresolved.
