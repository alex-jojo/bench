## Transition rules

Infer how the requested action changes the pre-action state by applying configuration-specific rules for each key:
- **K1 (R):** When R cards are SPLIT, swap positions 1-2 (validated in H07 step3). When both R cards are in BOTH_RIGHT, move first card to end (as in H09). Requires at least two confirmed examples before applying.
- **K2 (B):** When B cards are SPLIT, swap positions 1-5 (as in H07 step5). When both B cards are in BOTH_LEFT/BOTH_RIGHT, perform distinct swaps (as in H19 step4). Must verify consistency across 2+ observations for each configuration.
- **K3 (G):** When G cards are SPLIT, swap positions 1-5 (as in H19 step3). When both G cards are in BOTH_RIGHT, swap positions 2-4 (as in H07 step2). Requires explicit testing of all three configurations (BOTH_LEFT, SPLIT, BOTH_RIGHT) before generalizing.

All rules must be validated with ≥2 confirmed examples in the same configuration to avoid overgeneralization (per clusters 100/103).