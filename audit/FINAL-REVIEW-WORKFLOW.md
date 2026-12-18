# Final author-led review and evidence register

This is a planning and human-review workflow, not thesis text, an assessment, or an independent grade. The student owns the final wording, evidence and submission. Use the current official assessment instructions and rubric rather than historical examples. See [assessment rules](../01-assessment-rules.md) and [marking checklist](../03-marking-checklist.md).

## Gate before reviewing any submitted assessment

- Confirm current assessment instructions, rubric edition, date, and permitted assistance.
- **AI-assisted assessment review: blocked unless an applicable documented exception from the authorized instructor/course coordinator explicitly permits it.**
- Do not upload assessment files, confidential data, authorization correspondence, participant identities, or secret material to this public repository.
- Installation and synthetic testing of an auditor do not authorize review of real assessments.
- If permission is absent, use this checklist manually. Do not generate target-derived marks, feedback or replacement academic prose with AI.
- If permission is granted, record scope and date locally (not the private correspondence), use a fixed source revision, and stop on uncertainty or revoked permission.

## Review sequence (manual until authorization)

Before each section: record rubric IDs and highest-band conditions, scope, author task, and genuine evidence required. After each section: record the student's verified locations, actual evidence, unresolved issues, and next step. No estimated scores until an authorized review. Do not equate draft completion with verified correctness.

| Marking area | Weight | Highest-band verification (use live rubric) | Status |
|---|---:|---|---|
| Introductory contents | 5 | Required material, accurate abstract and truthful declaration | Pending human verification |
| Listings | 5 | Automatic lists, links, symbols/abbreviations and first-use expansion | Pending human verification |
| Introduction | 5 | Rationale, measurable objectives, proposed solution and report overview | Pending human verification |
| Background work | 20 | Relevant theory, justified technology alternatives, credible related work and references | Pending human verification |
| Requirements | 10 | Elicitation records, clear prioritised requirements, constraints and detailed appendix evidence | Pending human verification |
| Solution design | 10 | Requirements-to-design coverage, suitable detailed diagrams, algorithms and data structures, justified decisions | Pending human verification |
| Implementation | 10 | Reproducible important implementation steps, verified code/config extracts, supporting appendix | Pending human verification |
| Testing and manuals | 10 | Authentic expected/actual results, participants and selection, limitations, requirements-to-tests traceability, two manuals | Pending human verification |
| Discussion and conclusion | 20 | Critical reflection, achievement against actual objectives, issues, LESPI, future work, experience and conclusion | Pending human verification |
| References | 5 | Current rubric thresholds, accurate APA entries, bidirectional citations, personally verified sources | Pending human verification |
| **Total** | **100** | No grade inferred from this checklist | Not assessed |

## Per-section evidence and change register

| Revision | Criterion | Page / section | Official requirement | Author's verification or evidence needed | Action | Status | Rechecked by |
|---|---|---|---|---|---|---|---|
| — | — | — | — | — | — | Not started | — |

Retain the five appendix categories in the approved template. The formal instructions specify a 10,000-word maximum excluding appendices; confirm any newer Moodle instruction, and do not assume other exclusions. Appendices support marking within the relevant criteria. Avoid dumping irrelevant source files; require readable, referenced, versioned evidence. Anonymize survey evidence and distinguish informal feedback from task-based testing. Do not fabricate results, references, deployment claims, or stakeholder acceptance.

## Repository-local rubric auditor

Read [the adapted examiner protocol](rubric-auditor/SKILL.md) before each permitted review (manual checklist otherwise). Use [the section-review ledger](rubric-auditor/SECTION-REVIEW.md) for every section and [the score calculator](rubric-auditor/score.py) to check complete linear ledgers; [the synthetic fixture](rubric-auditor/synthetic-ledger.json) is not a real thesis assessment.

## Auditor readiness (synthetic only)

- Strict mode, permission gate, independent examiners, adversarial challenge and chief moderation.
- Deterministic weighted ledger checks, explicit deduction rule with its unit, alternative scenarios where wording is ambiguous.
- Output set when review is authorized: `rubric-audit-report.md`, `rubric-audit-scores.json`, `improvement-checklist.md`. Preserve the submission. Record each actually invoked agent and incomplete coverage.
- Author-led writing checks: clarity, concision, consistent terminology, firsthand experience, evidence and limitations. Never write in place of the student or attempt to evade assessment integrity controls.
- Synthetic fixture testing is not evidence of a real assessment, and native tool compatibility must be verified on the intended machine. Do not claim official or guaranteed marks.
