# Conversational AI: human-centred design notes

**Ijeoma Chiemela | Public portfolio note**

A conversation should make a task easier, not create a new burden. In social impact settings, that requires careful attention to literacy, accessibility, trust, language, agency and service availability.

## Translating a user journey into requirements

1. Identify the user's goal and the context in which the question arises.
2. Determine whether the assistant can safely address that goal.
3. Make the scope and limitations understandable.
4. Ask only for information necessary to provide useful assistance.
5. Provide concise, evidence-grounded information in accessible language.
6. Offer an optional next step, including human support when appropriate.
7. Allow correction, a change of topic, or a graceful end to the interaction.

## Example acceptance criteria

These are illustrative, general requirements, not EdgeBot's internal prompt library.

| Requirement | Observable check |
|---|---|
| Context continuity | A follow-up question is interpreted consistently without inventing personal facts. |
| Accessibility | A response avoids unnecessary jargon and can be understood without specialist knowledge. |
| User agency | Suggestions are optional and do not shame, pressure or manipulate users. |
| Uncertainty | The assistant acknowledges unsupported claims instead of improvising an answer. |
| Topic change | The user can redirect a conversation without being trapped in a scripted path. |
| Scope boundary | Requests outside the assistant's remit receive an appropriate limitation and next step. |

Behavioural design should respect autonomy. A successful conversation can be short, and the ability to leave is a feature.

Related: [safety and referral](safety-and-referral.md) and [testing and evaluation](testing-and-evaluation.md).
