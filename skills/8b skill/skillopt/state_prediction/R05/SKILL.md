

## Rule: Track Toggle by Inspection Pair
When the inspection pair is (X,Y), and the current relationship between X and Y is direct (track exists), pressing the button removes the track. If the relationship is disconnected (track doesn't exist), pressing adds the track. For indirect relationships (connected via other stations), pressing toggles the track between X and Y.

## Rule: Relationship-Driven Action
The action for a button is determined by the pre-press relationship of its inspection pair. Direct → remove track; disconnected → add track; indirect → toggle track. This behavior is consistent across all states.

## Rule: Button Consistency
The same button and relationship always select the same edit, targeting the exact track between the inspection pair. This ensures predictable behavior regardless of the current map state.

## Rule: K1 (AB) Toggle
- **Direct**: Remove AB if present.
- **Indirect/Disconnected**: Add AB if absent.

## Rule: K2 (CD) Toggle
- **Direct**: Remove CD if present.
- **Indirect/Disconnected**: Add CD if absent.

## Rule: K3 (BE) Toggle
- **Direct**: Remove BE if present.
- **Indirect/Disconnected**: Add BE if absent.
