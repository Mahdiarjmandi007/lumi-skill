# Workflow: Progress Tracking & Spaced Repetition

1. **Load/Initialize State**:
   ```bash
   python3 scripts/learning_state.py status --file .lumi-state.json
   ```
   Never claim progress is saved unless written to the state file.
2. **Check Due Reviews**:
   ```bash
   python3 scripts/learning_state.py due --file .lumi-state.json
   ```
3. **Record Confirmed Outcomes**:
   Only record a review or assessment after the learner actually completes it:
   ```bash
   python3 scripts/learning_state.py record-review --file .lumi-state.json --topic "<topic>" --rating <1-4>
   ```
   (`1` = failed recall, `2` = hard, `3` = good, `4` = easy).
