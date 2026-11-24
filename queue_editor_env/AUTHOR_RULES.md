# Queue Editor: twelve instance rule tables

This author reference specifies the hidden effects for Q01 through Q12. Each instance keeps the same rules across all of its training histories and held-out questions.

## Simulator rules

A queue has six distinct cards: two red, two blue and two green. Positions are numbered 1 to 6 from front to back. Slots 1–3 are the left half, and slots 4–6 are the right half. The default prompt tells the learner that the same key can have different effects in different queue states.

To press a key, locate the two cards of its inspection color in the original queue. Select **BOTH_LEFT** if both cards are in the left half, **SPLIT** if one is in each half, or **BOTH_RIGHT** if both are in the right half. Apply the corresponding effect once. The three branches of a key have different effects. A rule may rearrange cards of any color. Goals and remaining presses do not change the effects.

In a goal episode, reach the exact target order within the episode’s budget. In a held-out question, predict the complete queue after one specified press.

## Reading the author tables

Q01 retains the color-relative movements of the original design. In Q02–Q12, every action refers to numbered slots in the queue before the press. An exchange swaps the occupants of its two slots and leaves all other slots unchanged. A move takes one card out of its slot, puts it at the front or back, and preserves the relative order of the five other cards. The explicit full-rules control supplies the inspection colors and branch definitions together with the effects.

For example, Q02 K1 inspects blue. In `[B1, R1, B2 | R2, G1, G2]`, both blue cards are in the left half. The rule exchanges slots 2 and 5, giving `[B1, G1, B2 | R2, R1, G2]`. Both blue cards retain their positions while a red and a green card exchange positions. The vertical bar marks the boundary.

## Q01

| Key | Inspection color | BOTH_LEFT | SPLIT | BOTH_RIGHT |
| --- | --- | --- | --- | --- |
| K1 | Red | Exchange the two red cards | Move the rightmost red card to the front | Move the leftmost red card to the back |
| K2 | Blue | Move the rightmost blue card to the back | Exchange the two blue cards | Move the leftmost blue card to the front |
| K3 | Green | Move the leftmost green card to the back | Move the rightmost green card to the back | Exchange the two green cards |

## Q02

| Key | Inspection color | BOTH_LEFT | SPLIT | BOTH_RIGHT |
| --- | --- | --- | --- | --- |
| K1 | Blue | Exchange slots 2 and 5 | Move the card in slot 4 to the front | Move the card in slot 3 to the back |
| K2 | Green | Move the card in slot 2 to the back | Exchange slots 3 and 6 | Move the card in slot 5 to the front |
| K3 | Red | Move the card in slot 3 to the front | Move the card in slot 4 to the back | Exchange slots 1 and 4 |

## Q03

| Key | Inspection color | BOTH_LEFT | SPLIT | BOTH_RIGHT |
| --- | --- | --- | --- | --- |
| K1 | Green | Move the card in slot 5 to the front | Exchange slots 1 and 3 | Move the card in slot 2 to the back |
| K2 | Red | Move the card in slot 6 to the front | Move the card in slot 3 to the front | Exchange slots 2 and 6 |
| K3 | Blue | Exchange slots 3 and 5 | Move the card in slot 1 to the back | Exchange slots 2 and 4 |

## Q04

| Key | Inspection color | BOTH_LEFT | SPLIT | BOTH_RIGHT |
| --- | --- | --- | --- | --- |
| K1 | Red | Move the card in slot 4 to the back | Move the card in slot 3 to the back | Exchange slots 1 and 6 |
| K2 | Green | Exchange slots 2 and 4 | Move the card in slot 3 to the back | Move the card in slot 6 to the front |
| K3 | Blue | Move the card in slot 3 to the front | Exchange slots 4 and 6 | Move the card in slot 2 to the back |

## Q05

| Key | Inspection color | BOTH_LEFT | SPLIT | BOTH_RIGHT |
| --- | --- | --- | --- | --- |
| K1 | Blue | Exchange slots 3 and 5 | Move the card in slot 1 to the back | Move the card in slot 4 to the front |
| K2 | Red | Move the card in slot 6 to the front | Exchange slots 2 and 5 | Exchange slots 2 and 4 |
| K3 | Green | Move the card in slot 2 to the back | Move the card in slot 5 to the front | Exchange slots 1 and 4 |

## Q06

| Key | Inspection color | BOTH_LEFT | SPLIT | BOTH_RIGHT |
| --- | --- | --- | --- | --- |
| K1 | Green | Move the card in slot 2 to the back | Exchange slots 4 and 6 | Move the card in slot 3 to the front |
| K2 | Blue | Move the card in slot 4 to the front | Move the card in slot 1 to the back | Exchange slots 2 and 6 |
| K3 | Red | Exchange slots 1 and 5 | Move the card in slot 6 to the front | Move the card in slot 4 to the back |

## Q07

| Key | Inspection color | BOTH_LEFT | SPLIT | BOTH_RIGHT |
| --- | --- | --- | --- | --- |
| K1 | Blue | Move the card in slot 4 to the front | Move the card in slot 3 to the back | Exchange slots 2 and 4 |
| K2 | Red | Exchange slots 1 and 5 | Move the card in slot 5 to the front | Move the card in slot 2 to the back |
| K3 | Green | Move the card in slot 1 to the back | Exchange slots 3 and 6 | Move the card in slot 4 to the back |

## Q08

| Key | Inspection color | BOTH_LEFT | SPLIT | BOTH_RIGHT |
| --- | --- | --- | --- | --- |
| K1 | Green | Move the card in slot 3 to the back | Exchange slots 1 and 4 | Move the card in slot 5 to the front |
| K2 | Red | Move the card in slot 4 to the front | Move the card in slot 2 to the back | Exchange slots 3 and 5 |
| K3 | Blue | Exchange slots 2 and 6 | Move the card in slot 6 to the front | Move the card in slot 3 to the front |

## Q09

| Key | Inspection color | BOTH_LEFT | SPLIT | BOTH_RIGHT |
| --- | --- | --- | --- | --- |
| K1 | Red | Exchange slots 3 and 6 | Move the card in slot 4 to the front | Move the card in slot 1 to the back |
| K2 | Blue | Move the card in slot 2 to the back | Exchange slots 1 and 5 | Move the card in slot 3 to the front |
| K3 | Green | Move the card in slot 5 to the front | Move the card in slot 3 to the back | Exchange slots 2 and 4 |

## Q10

| Key | Inspection color | BOTH_LEFT | SPLIT | BOTH_RIGHT |
| --- | --- | --- | --- | --- |
| K1 | Green | Move the card in slot 6 to the front | Exchange slots 1 and 3 | Move the card in slot 4 to the back |
| K2 | Blue | Exchange slots 3 and 5 | Move the card in slot 2 to the back | Move the card in slot 4 to the front |
| K3 | Red | Move the card in slot 1 to the back | Move the card in slot 5 to the front | Exchange slots 2 and 6 |

## Q11

| Key | Inspection color | BOTH_LEFT | SPLIT | BOTH_RIGHT |
| --- | --- | --- | --- | --- |
| K1 | Red | Move the card in slot 4 to the back | Move the card in slot 3 to the front | Exchange slots 2 and 5 |
| K2 | Green | Move the card in slot 6 to the front | Exchange slots 4 and 6 | Move the card in slot 1 to the back |
| K3 | Blue | Exchange slots 1 and 4 | Move the card in slot 2 to the back | Exchange slots 3 and 6 |

## Q12

| Key | Inspection color | BOTH_LEFT | SPLIT | BOTH_RIGHT |
| --- | --- | --- | --- | --- |
| K1 | Blue | Exchange slots 2 and 4 | Move the card in slot 5 to the front | Move the card in slot 3 to the back |
| K2 | Green | Move the card in slot 1 to the back | Exchange slots 3 and 6 | Move the card in slot 4 to the front |
| K3 | Red | Move the card in slot 3 to the front | Move the card in slot 4 to the back | Exchange slots 1 and 6 |
