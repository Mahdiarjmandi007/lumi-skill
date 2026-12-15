# `/lumi-review` — Spaced Repetition Review

Conduct a spaced-repetition review of previously learned topics.

## Execution Steps

Follow [workflows/progress-tracking.md](../workflows/progress-tracking.md):
1. Query due topics via `python3 scripts/learning_state.py due`.
2. Present active-recall prompts one at a time before revealing answers.
3. Record confirmed recall outcomes (`1`=fail, `2`=hard, `3`=good, `4`=easy) via `learning_state.py record-review`.
4. Trigger [workflows/adaptive-learning.md](../workflows/adaptive-learning.md) recovery if a topic fails repeatedly.
