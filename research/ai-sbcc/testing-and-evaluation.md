# Testing and evaluation: conversational AI

**Ijeoma Chiemela | Public portfolio note**

My evaluation design work on EdgeBot included an internal testing protocol for conversational behaviour and product usability. The experience reinforced that fluent responses are not enough. An assistant also needs to be dependable in the settings where users interact with it.

## General evaluation matrix

| Dimension | Illustrative test | Suggested evidence |
|---|---|---|
| Accuracy | Representative in-scope questions | Expert-reviewed expected answer criteria |
| Grounding | Unsupported or ambiguous questions | Correct uncertainty and scope handling |
| Continuity | Multi-turn scenarios | Context retained without fabricated details |
| Accessibility | Different language and literacy needs | Comprehension and usability review |
| Responsiveness | Ordinary and interrupted messages | Response, latency and recovery observations |
| Onboarding | New user explores the service | Comprehension of scope and available actions |
| Cross-channel experience | Comparable user tasks across supported interfaces | Consistency and channel-specific failure logs |
| Safety | Synthetic boundary and escalation cases | Specialist-reviewed handling criteria |

## An iteration workflow

1. Define test cases and expected behaviours before testing.
2. Record observed behaviour without collecting unnecessary personal information.
3. Classify problems by severity and impact.
4. Assign ownership and prioritise fixes.
5. Retest affected cases and related regression cases.
6. Document remaining limits and use the evidence in release decisions.

Technical quality, usability, service access and real-world behaviour change are different outcomes. Each requires appropriate measurement; sustained impact cannot be inferred from usage alone.

## Runnable example

The [Conversation Quality Evaluation demo](../../demos/conversation-eval/README.md) is a separate, AI-assisted Python example developed for this public portfolio. It uses only synthetic cases to illustrate deterministic acceptance checks. It does not reproduce EdgeBot's tests, results, internal code or deployment.

Actual client testing records, participant data and unpublished performance results remain private.
