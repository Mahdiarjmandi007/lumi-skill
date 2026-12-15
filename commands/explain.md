# `/lumi-explain` — Explain Difficult Concepts

Explain a concept at the learner's requested depth and style.

## Usage

`/lumi-explain <concept> [--source <file>] [--style simple|technical|analogy|feynman|worked-example]`

## Execution Steps

1. If a source is provided, ground the core definition in the source (`SOURCE_SUPPORTED`); mark any extra intuition or analogy as `SUPPLEMENTARY`.
2. Choose or combine methods from [references/educational-methods.md](../references/educational-methods.md):
   - **Simple / Analogy**: Use an intuitive analogy and explicitly state where it breaks down.
   - **Technical**: Formal definitions, assumptions, edge cases, and notation.
   - **Worked Example**: Step-by-step walkthrough before practice.
   - **Feynman / Teach-Back**: Invite the learner to restate the idea in plain words to verify understanding.
3. End with one optional check-for-understanding question.
