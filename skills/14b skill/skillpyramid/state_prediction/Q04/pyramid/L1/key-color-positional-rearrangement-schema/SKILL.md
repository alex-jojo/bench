---
name: key-color-positional-rearrangement-schema
description: |
  High-level schema for key-activated card rearrangement based on inspected color distribution
---

### Key-Color Positional Rearrangement Schema  

**Purpose**  
Define the conditional logic governing how pressing a key (K1, K2, K3) transforms the queue based on the spatial configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT) of the two cards of the key’s inspected color.  

**When to Use**  
Apply this schema when executing key presses in scenarios where the queue contains exactly two cards of each color (R, G, B), and the action depends on the spatial relationship between the two cards of the inspected color.  

**Inputs / Expected Context**  
- A queue of six distinct cards with two cards each of colors R, G, B  
- A key press (K1, K2, or K3) corresponding to a specific inspected color (R, G, or B)  
- The current positions of the two cards of the inspected color (BOTH_LEFT, BOTH_RIGHT, or SPLIT)  

**Workflow**  
1. Identify the inspected color based on the pressed key:  
   - K1 → R  
   - K2 → G  
   - K3 → B  
2. Determine the positional configuration of the two cards of the inspected color:  
   - **BOTH_LEFT**: Both cards in positions 1–3  
   - **BOTH_RIGHT**: Both cards in positions 4–6  
   - **SPLIT**: One card in positions 1–3, one in positions 4–6  
3. Apply the key-specific rearrangement rule for the identified configuration. The exact transformation (e.g., swapping, moving, reversing, or shifting cards) varies by key and configuration, as defined in lower-level skills.  

**Verification**  
- Confirm that the action aligns with the observed behavior for the key’s inspected color and its current configuration.  
- Ensure the transformation adheres to the conditional logic described in the lower-level skills for the specific key and configuration.  

**Constraints / Guardrails**  
- The exact rearrangement depends on the key and configuration; consult lower-level skills for detailed rules.  
- Avoid assuming uniform behavior across keys or configurations—each key-color pair has distinct rules.  
- This schema does not replace lower-level skills but provides a framework for their implementation.  

**Output**  
A high-level abstraction of the conditional logic governing key-activated card rearrangements, enabling systematic application of lower-level rules based on color distribution and key selection.
