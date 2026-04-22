Write-up — Deterministic Reflection Tree Design

1. Objective

The goal of this assignment was to design a deterministic reflection system that helps an employee make sense of their day through structured thinking. The system does not attempt to evaluate or score the user. Instead, it guides them to locate how they interpreted events across three psychological axes:

    -Locus (Internal ↔ External)
    -Orientation (Contribution ↔ Entitlement)
    -Radius (Self ↔ Others)

The output is not a judgment, but a clearer articulation of how the user “showed up” on that particular day.

2. Design Philosophy

The central design decision was to treat reflection as a classification problem, not a questioning problem.

Instead of asking open-ended or descriptive questions, each question is designed to:

    -Capture a specific behavioral pattern
    -Force a discrete, mutually exclusive choice
    -Map directly to a single psychological signal

This ensures that:

    -The system remains fully deterministic
    -No interpretation is required at runtime
    -The same inputs always produce the same outputs

In this sense, the intelligence of the system is entirely embedded in the structure of the tree.

3. Axis Design Rationale

Axis 1: Locus (Internal vs External)
    This axis captures how the user attributed control during the day.

    The questions were designed around:

        -First reaction to disruption
        -Action vs inaction under uncertainty
        -Attribution of successful outcomes

    The key design choice here was to avoid abstract framing (e.g., “Did you take responsibility?”) and instead focus on observable responses (e.g., “What did you do first when something didn’t go as planned?”).

    Branching is introduced early in this axis to differentiate between:

        -Users who act despite uncertainty
        -Users who defer or pause due to external dependence

    This allows reflections to be more context-specific rather than generic.

Axis 2: Orientation (Contribution vs Entitlement)
    This axis examines whether the user’s focus was on value creation or expectation.

    The questions target:

        -Behavior outside formal responsibility
        -Motivation behind helping or not helping
        -Perception of recognition and fairness

    A key challenge here was that entitlement is often not consciously recognized by the user. To address this, options were framed in neutral, realistic terms (e.g., “Focused on my assigned work”) rather than explicitly negative language.

    Branching distinguishes between:

        -Active contributors (who go beyond scope)
        -Passive participants (who remain within defined roles)

    This allows reflections to highlight the difference between stability and growth.

Axis 3: Radius (Self vs Others)
    This axis captures the breadth of perspective in decision-making.

    The questions focus on:

        -Who was considered during decisions
        -Awareness of team and system-level impact
        -Scope of concern (self → team → system)

    The progression of options is intentionally layered:

        -Self → Team → Individual → System

    Branching separates:

        -Narrow focus (task-centered thinking)
        -Broad focus (system-aware thinking)

    This axis builds naturally on the previous two:

        -Agency (Axis 1) enables contribution (Axis 2)
        -Contribution expands perspective (Axis 3)

4. Question Design Principles

Across all axes, the following constraints were enforced:

    -Behavioral grounding
        Questions are based on actions and reactions, not self-perception.

    -Mutual exclusivity
        Each option is designed so that only one clearly applies in a given moment.

    -Signal clarity
        Each option maps to exactly one axis direction (no mixed signals).

    -Non-moralizing tone
        Options are framed neutrally to avoid biasing user responses.

    -Context independence
        Questions apply to most workdays and are not tied to specific events.

5. Branching Strategy

Instead of a linear flow, the tree introduces early and mid-axis decisions.

This allows:

    -Different follow-up questions based on initial tendencies
    -More specific reflections tailored to the path taken
    -A conversational feel rather than a survey

The trade-off was between:

    -Depth vs complexity

Adding more branches increases personalization but also increases tree size and maintenance complexity. The current design balances this by:

    -Introducing one major split per axis
    -Maintaining readability and traceability

6. Signals and State
Each option emits a signal such as:

    -axis1:internal
    -axis2:contribution

These signals are accumulated in a simple state object.

At decision nodes:

    -Counts are compared
    -The dominant direction is determined
    -The tree routes to the corresponding reflection

No probabilistic model or scoring system is used. The system relies entirely on deterministic tallies.

7. Reflections

Reflections are designed to:

    -Acknowledge the user’s pattern without judgment
    -Introduce a subtle reframe
    -Maintain a neutral, colleague-like tone

They avoid:

    -Prescriptive advice
    -Motivational language
    -Absolute statements

The goal is not to correct the user, but to increase awareness of alternative interpretations.

8. What I Would Improve With More Time

    -Deeper branching per axis
        Introduce secondary splits for extreme cases (e.g., consistently external locus).

    -Context-aware reflections
        Use interpolation more extensively to reference earlier answers and make reflections more personalized.

    -Temporal consistency tracking
        Extend the system across multiple days to identify patterns over time rather than a single session.

    -Edge-case coverage
        Refine options to better handle ambiguous or mixed-behavior scenarios.

9. Key Insight

The most significant realization during this assignment was that:

    -The quality of reflection is determined not by how many questions are asked, but by how precisely the answer space is defined.

Constraining the user to fixed options forces clarity—both in system design and in user thinking. This constraint transforms reflection from a vague activity into a structured, repeatable process.

10. Conclusion

This system demonstrates how psychological concepts can be encoded into a deterministic structure without relying on AI at runtime.

By converting abstract human behavior into:

    -discrete choices
    -structured signals
    -deterministic paths

the system enables consistent, auditable reflection while preserving depth and nuance.

The result is not an evaluation tool, but a guided thinking system that helps users better understand how they navigated their day.