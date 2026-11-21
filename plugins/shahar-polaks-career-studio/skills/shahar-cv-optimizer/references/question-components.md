# Questions with selectable answers

Use this guide when a missing preference, constraint, or direction can be answered with a few clear choices. Prefer the host's real question component when supported. Keep the same focused conversation when it is unavailable.

## Choose the right question format

- Read the request, supplied material, and prior answers first. Ask only a question that would change the next useful step; do not display a choice just because a component exists.
- Ask one or two questions per round, usually one. Count prose follow-ups as questions too. Keep prompts and options in the conversation language; this does not change the English CV default.
- Use selectable answers for bounded choices such as whether a target vacancy exists, the desired work focus, or a genuinely unresolved delivery preference. Generate relevant options from the candidate's context instead of assuming a technical career, seniority, or management ambition.
- Offer two to four short, distinct options where the component permits. Use a single selection for mutually exclusive routes; allow multiple selections when several preferences can apply. Include uncertainty when relevant, and always leave a specific free-text alternative so the candidate is not forced into an inaccurate answer.
- Ask open questions for real examples, responsibilities, personal contributions, outcomes, and missing facts that cannot fit honest choices. Do not turn achievements, technologies, metrics, or qualifications into suggested claims to select.
- Separate preferences from evidence. Wanting a leadership role is not proof of management experience. A selected answer supports only what the candidate actually confirmed; use a focused follow-up when scope or attribution matters.
- Do not ask for a CV language routinely. Write the CV in English unless the user requests another language. Do not insert template, language, or format menus into a task that is already clear.

## Use the available host capability

Check the capabilities actually advertised in the current host instructions, tools, or installed skills. This reference is not proof that a widget or tool is available.

1. **ChatGPT question component:** when the host advertises `ask_user_input`, use its supported widget syntax and current schema. If the Ask User Input skill is available, follow it. Add one short conversational sentence before the widget, then end the response and wait for the answer. Do not display its JSON or Markdown code fence to the candidate.
2. **Native question tool:** when a question tool such as `request_user_input` is exposed and permitted in the current mode, use its actual schema and limits. Preserve a free-text route. Do not invent tool names, parameter fields, multi-selection support, or availability. Do not label a factual claim as recommended; use an ordinary question if the tool would force a misleading recommendation.
3. **Plain-text fallback:** ask the same short question with concise numbered choices and an explicit invitation to answer in their own words. Do not imitate clickable buttons or claim the choices are interactive.

When more than one native option is available, follow the host's preferred mechanism. Do not require the candidate to install a plugin, connect a browser, or open an external form to answer. Consume the next answer and continue the CV workflow instead of repeating the choice. If a component returns no answer, use the existing evidence where possible without treating an unselected option as a fact.

## ChatGPT example

Use this only when `ask_user_input` is supported and the target context is genuinely unknown. Skip it when the candidate has already supplied a vacancy, a role, or said they have no target yet.

Conversational introduction: "אפשר להכין קורות חיים גם בלי משרה מסוימת. נתחיל מהכיוון שלכם."

Render the following as the supported component, not as a code block:

```text
genui{"ask_user_input":{"questions":[{"question":"מאיפה נתחיל?","options":["יש לי משרה ספציפית","יש לי תפקיד רצוי, בלי משרה מסוימת","עוד אין לי כיוון מוגדר"],"type":"single_select","free_text_placeholder":"תארו את הכיוון או את מה שתרצו להכין"}]}}
```

After the answer, request only the next missing input. For a supplied vacancy, read its requirements. For a known role, work toward a complete role-focused CV. For an undecided candidate, ask about the work they have done or want to do, or draft a general CV from sufficient confirmed experience. Do not keep asking for a posting or make later vacancy tailoring a condition of completion.

For a plain-text host, the same choices may be a short numbered list followed by "אפשר גם לתאר במילים שלכם." Keep open evidence questions conversational, for example: "ספרו על פרויקט אחד: מה היה החלק שלכם, ומה השתנה בעקבות העבודה?"
