---
name: conditional-color-based-card-rearrangement-strategy
description: |
  High-level guidance for executing card rearrangements based on color distribution and key-specific rules determined by lower-level skills.
---

# Conditional Color-Based Card Rearrangement Strategy  

## Purpose  
Provide a structured approach to determine and apply the correct card rearrangement logic based on the inspected color's spatial configuration (BOTH_LEFT, SPLIT, BOTH_RIGHT) and the associated key-specific transformation rules defined in lower-level skills.  

## When to Use  
Apply this strategy when executing key presses (K1/B, K2/G, K3/R) to rearrange a queue of six distinct cards, where each color (R, B, G) occurs exactly twice. The strategy dynamically selects the appropriate lower-level skill based on the current state of the queue.  

## Inputs / Expected Context  
- A queue of six cards with distinct IDs and colors (R, B, G).  
- Inspection rules mapping keys to colors (K1→B, K2→G, K3→R).  
- Prior knowledge of the card positions (1–6) and their color distribution.  

## Workflow  
1. **Identify the inspected color** based on the key pressed (K1: B, K2: G, K3: R).  
2. **Determine the spatial configuration** of the two cards of that color:  
   - **BOTH_LEFT**: Both cards in positions 1–3.  
   - **SPLIT**: One card in positions 1–3, one in 4–6.  
   - **BOTH_RIGHT**: Both cards in positions 4–6.  
3. **Select and apply the corresponding lower-level skill** for the inspected color and configuration. For example:  
   - If K1 (B) is pressed and the B cards are in **BOTH_LEFT**, use `state-prediction-q02-h01` to execute the defined swap.  
   - If K2 (G) is pressed and the G cards are **SPLIT**, use `state-prediction-q02-h02` to move the right G card to position 3.  
   - If K3 (R) is pressed and the R cards are **BOTH_RIGHT**, use `state-prediction-q02-h03` to rotate the first three elements.  

## Verification  
- Confirm that the selected lower-level skill matches the current color and configuration.  
- Ensure the queue state changes according to the rules defined in the chosen skill.  
- Validate that the transformation adheres to constraints (e.g., card IDs remain distinct, no invalid positions).  

## Constraints / Guardrails  
- This strategy assumes that the lower-level skills (`state-prediction-q02-hXX`) are available and have been validated for their specific configurations.  
- Unobserved configurations (e.g., untested splits or both-half states) may require additional validation or fallback mechanisms.  
- This strategy does not enforce identical operations across skills; it captures the shared structural logic of conditionally applying rules.  

## Output  
A rearranged queue state resulting from the application of a lower-level skill, selected based on the inspected color's spatial configuration.  

```text  
[reuse skill: color-based-card-rearrangement-logic | when: key press with known color configuration | provides: conditional rule selection framework]  
```
