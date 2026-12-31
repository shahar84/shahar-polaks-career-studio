# Shahar Polak Career Studio

<p align="center">
  <img src="plugins/shahar-polaks-career-studio/assets/career-studio-icon.png" alt="Career Studio's yellow duck mascot wearing tortoiseshell glasses" width="180" height="180">
</p>

**Build an English CV through the right questions about your experience, with or without a specific job.**

Start with a job posting, a target role, or whatever background you already have. Career Studio asks focused questions about your relevant work and turns your answers into a complete CV. With a specific vacancy, it tailors the emphasis to that job; without one, it builds a CV for your chosen direction or existing experience. The conversation can be Hebrew or English; the CV is in English unless you request another language. An existing CV is optional. LinkedIn improvement and interview preparation are also available.

<p dir="rtl"><strong>השאלות הנכונות. הניסיון שלכם. קורות חיים עם משרה ספציפית או בלעדיה.</strong><br>מתחילים מהמשרה, מהתפקיד הרצוי או מהניסיון הקיים, ועונים על שאלות ממוקדות. אפשר לנהל את השיחה בעברית ולהתחיל גם בלי קורות חיים מוכנים. קורות החיים באנגלית, אלא אם תבקשו אחרת.</p>

[Start here](#start-with-one-task) · [See an example](#what-a-useful-result-looks-like) · [ChatGPT setup](#set-up-in-chatgpt) · [Claude Code](#install-in-claude-code) · [Codex](#install-in-codex) · [Support](#support)

**Availability:** this repository is a source-available beta for personal career use. Follow the setup instructions below to use it in a supported host. ChatGPT setup creates a private plugin; a public directory installation link is not currently provided here.

## Who this helps

Use Career Studio for a first professional CV, a career change, an experienced individual-contributor role, or an engineering leadership application. The review adapts to your target and the evidence you provide. For example, a Head of Engineering review should examine actual leadership scope, delivery, and business partnership; a junior review can draw on coursework and projects.

## Start with one task

Choose a task in your own words. There is no need to complete a questionnaire first.

### 1. Build a CV with or without a specific job

Share a posting if you have one, or name a target role. If you have not chosen a direction, start from your experience. A current CV or rough background is enough to begin; short questions can also build the material from scratch.

```text
Help me build an English CV for this job. Ask me about the relevant experience that is missing from my current CV.
```

```text
I do not have a specific job in mind. Help me build a CV from my experience and ask only what will improve it.
```

The workflow reads the material, identifies the most useful evidence for the job or direction, and asks one or two focused questions at a time. When a choice about your goals or preferences would help, it prefers tappable options with a free-text answer when your host supports them. Experience and achievement questions stay open when a real example is needed. It uses your answers to select the summary, achievements, technical language, and emphasis without inventing numbers, titles, or responsibilities.

When enough evidence is available, it writes the complete CV in English unless you ask for another language. If everything needed is already supplied, it proceeds directly. A specific posting is optional: a CV for your target role or existing background is a complete result, and you can request job-specific tailoring later. Review-only and formatting-only requests stay focused on that task.

### 2. LinkedIn profile improvement

Paste your headline, About section, or experience. Include the target role when you know it.

```text
Improve my LinkedIn headline and About section for my target role.
```

Expect a more focused headline, an About section grounded in your experience, and consistent positioning across LinkedIn and your CV. Browser review is available when the host and connection support it.

### 3. Interview preparation and STAR answers

Share an existing introduction or a few career highlights. For a behavioral question, start with a real event.

```text
Help me answer "Tell me about yourself" in 90 seconds.
```

Expect a spoken introduction, a useful rehearsal prompt, or a Situation, Task, Action, Result answer. Details already shared during CV work carry forward into interview preparation.

<details>
<summary><strong>אפשר להתחיל גם ככה, בעברית</strong></summary>

```text
זאת המשרה שאני רוצה. תשאל אותי את השאלות שצריך כדי להכין עבורה קורות חיים באנגלית.
```

```text
אין לי כרגע משרה ספציפית. תעזור לי להכין קורות חיים מהניסיון שלי, ותשאל רק מה שצריך.
```

```text
אני מכוון לתפקיד פיתוח בקאנד. תעזור לי לחדד את הכותרת וה-About בלינקדאין.
```

```text
יש לי ראיון. איך אני עונה על "ספר לי על עצמך" בלי לספר את כל קורות החיים?
```

</details>

## What a useful result looks like

**Fictional demonstration, not a customer result.** The sample candidate, Alex, says they replaced a nightly reporting cron job with an Airflow DAG. Their measured run time changed from six hours to 40 minutes.

> **Before:** Responsible for data pipelines.
>
> **After:** Migrated a nightly reporting job to an Airflow DAG, reducing runtime from six hours to forty minutes.

The stronger version uses facts supplied in the example. It does not add a cost saving, team size, or revenue claim. If the target role prefers Kafka and Alex has only used RabbitMQ, the review labels that experience as transferable rather than claiming production Kafka experience.

See the [complete fictional CV-to-pitch demonstration](plugins/shahar-polaks-career-studio/skills/shahar-cv-optimizer/references/first-result-demo.md) for the source facts, job match, LinkedIn headline, and interview introduction.

Career Studio is designed to flag details that need confirmation and keep them outside candidate-ready copy. Review the final wording before using it. AI output and third-party information can contain errors; the plugin does not guarantee ATS acceptance, interviews, or job offers.

## What is included

- **Three skills:** a short getting-started workflow, CV and LinkedIn optimization, and interview pitches and STAR answers.
- **Flexible CV creation:** build a complete CV for a vacancy, a target role, or your existing background; use choice components for useful questions when supported.
- **Role-specific analysis:** evidence inventory, job-match review, career narrative, and practical next steps.
- **Reusable templates:** [CV content and layout guides](plugins/shahar-polaks-career-studio/skills/shahar-cv-optimizer/templates/template-index.md), LinkedIn profile sections, application strategy, and interview preparation. The workflow selects and reads the relevant template before creating the requested material.
- **Editable CV files:** a shared renderer creates Classic, Crimson, Warm and Signal DOCX files from supported candidate content, with PDF conversion when LibreOffice is available. Classic is the default; you can request another style directly. The assistant identifies the template it used outside your CV and checks the finished pages. The reference PDFs remain visual examples, never candidate evidence.
- **Hebrew documents:** native right-to-left layout when requested, with mixed Hebrew/English contact details, dates, and technology names checked in the final output.
- **Interview practice:** role-specific preparation, evidence-based stories, questions for the employer, and mock interviews one question at a time.
- **Browser guidance:** requested LinkedIn profiles, job pages, and company research, with source and access limitations made explicit.

The working conversation can be Hebrew or English. Final CV and LinkedIn materials default to English unless you request another language. Interview pitches follow your language. Israel is the default job market unless your context indicates another country.

### Ask for a finished document

```text
Create my CV in the Classic template and give me an editable Word file and a PDF.
```

```text
תכין לי קורות חיים בעברית בתבנית Warm, בקובץ Word וב-PDF.
```

The assistant prepares the content and runs the [document export workflow](plugins/shahar-polaks-career-studio/skills/shahar-cv-optimizer/references/document-export.md) when the host provides Python and document tools. DOCX creation uses `python-docx`; PDF conversion uses LibreOffice. If a requested exporter is unavailable, it delivers the supported format and identifies what remains. Fonts can differ from the design references, and each finished file still needs visual and text review.

## Set up in ChatGPT

For a private copy, attach the standalone ZIP to a ChatGPT Work conversation with [Plugin Creator](https://chatgpt.com/plugins/plugin_connector_1p_e1a10c53223481918a42f1510ec46c1e?open_in_app) and send the following request.

> Use Plugin Creator to inspect the attached Career Studio ZIP. Create a private plugin from it, or ask before updating an existing copy. Keep all three skills, templates, fonts and the renderer together. Return the plugin link.

Open the returned link and choose Install or Enable if prompted. Availability depends on your account and workspace settings. Leave your CV out of the setup conversation. Start a new conversation with Career Studio once installed.

### Build the standalone ZIP

```bash
python3 -m pip install -r scripts/requirements-validation.txt
python3 scripts/package_public.py
```

Use `dist/career-studio-public-0.15.0.zip`. This build includes the four themes, Hebrew layout, reference PDFs and local rendering code. It needs no MCP server, connected app or publisher-hosted service. File output depends on the document tools in the chat. The older private installer and experimental hosted exporter are separate from this distribution.

### Browser-assisted reviews

For example:

```text
Review my LinkedIn profile in the browser for this target role. Suggest changes
to my headline, About section, and experience, and flag facts to confirm.
```

Available access depends on the host, mode, connection, and tools in your conversation. Career Studio follows those tools' current capabilities, reports the sections it actually read, and keeps profile claims separate from confirmed candidate evidence. If the requested page cannot be accessed, paste the relevant text to continue. Complete any necessary sign-in through the host's supported browser flow.

A review produces suggested edits. Saving profile changes, sending messages, uploading a CV, or submitting an application requires a specific user request and the host's applicable approvals.

The Browser dependency is preserved for compatible private account or workspace installations. Public directory submission requires separate preparation. See the [launch preparation notes](docs/career-studio-launch.md) for sharing options, public listing copy, and the remaining publication steps.

## Install in Claude Code

```bash
claude plugin marketplace add shahar84/shahar-polaks-career-studio
claude plugin install shahar-polaks-career-studio@shahar-polaks-career-studio
```

Use the host's current plugin activation or reload flow, then describe the task. The package includes `career-studio-start`, `shahar-cv-optimizer`, and `interview-pitch` skills.

## Install in Codex

```bash
codex plugin marketplace add shahar84/shahar-polaks-career-studio
codex plugin add shahar-polaks-career-studio@shahar-polaks-career-studio
```

Start a new task with the plugin enabled. Browser access and document export vary by host, mode, and connected tools. Check the [changelog](plugins/shahar-polaks-career-studio/CHANGELOG.md) for the validation actually performed for each release.

## Support

For a bug or feature idea, [open a GitHub issue](https://github.com/shahar84/shahar-polaks-career-studio/issues). Include the plugin version, host, task, expected behavior, and a short redacted example. GitHub issues are public: leave out CVs, contact details, application records, and credentials.

Read the [support guide](plugins/shahar-polaks-career-studio/SUPPORT.md) for troubleshooting and feedback instructions, and the [privacy information](plugins/shahar-polaks-career-studio/PRIVACY.md) before sharing career materials. General contact is available through [Shahar's website](https://www.shaharpolak.com/).

## Development and license

The [evaluation harness](plugins/shahar-polaks-career-studio/skills/shahar-cv-optimizer/eval/README.md) documents how to check model behavior against the local plugin source, with source/version evidence recorded for each run. Package validation, renderer checks, and model evaluation are separate checks; passing one does not establish the others.

Free for individual personal career use under the [Shahar Polak Personal Use License 1.0](LICENSE). Host subscriptions or services may have their own requirements. This is source-available software, not an open-source license: redistribution, modification, commercial use, and competing use require written permission.
