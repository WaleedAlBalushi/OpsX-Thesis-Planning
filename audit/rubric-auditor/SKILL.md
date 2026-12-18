---
name: opsx-rubric-review
description: Evidence-first, rubric-based final review protocol for the OpsX planning repository. Manual checklist by default; AI-assisted review only within explicit assessment authorization.
---

# OpsX rubric review

This repository-local protocol adapts the useful mechanics of Rubric Auditor. It is not an installed Claude plugin, a transcript of the thesis, a source of submission prose, or a guarantee of a grade. Read [the final review workflow](../FINAL-REVIEW-WORKFLOW.md) and [assessment rules](../../01-assessment-rules.md) first.

## 1. Authority and scope
- Use the student's current official assessment instructions and marking workbook. Extract every criterion, subcriterion, maximum, band description, weight, explicit deduction, cap, and appendix dependency. Record source locations and conflicts. Historical samples and prior notes are not rules or proof of full marks.
- The assessment restriction on generative AI remains in force. Do not access, score, review or rewrite assessed work with AI without explicit applicable documented authorization from the course authority. If unavailable, the student uses the following procedure manually. Do not place assessment data, personal identifiers, or permission correspondence in the public repository.
- Freeze the target revision and authorized evidence scope. Record confirmed version and date locally; do not change the original document. Distinguish primary code/test evidence, documented results, author recollection, and unavailable evidence.

## 2. Review coverage and evidence
- Read the full relevant section and its dependencies, including actual diagrams and tables, not only text extraction; complete document coverage is required before issuing a complete score. Record scanned PDF page indices and printed page numbers. Mark unreadable or not supplied material as unverifiable rather than claiming it is absent.
- For each rubric requirement assign met / partial / missing / unverifiable / not applicable (with official justification). Identify exact section/page/figure/table/evidence location. Trace objectives → requirements → design → implementation → actual tests → discussion.
- Check credible source references both ways; verify claimed test counts, conditions, environment/version, expected vs actual results, and limitations. Distinguish survey ratings, observed usage, informal industry comments and structured acceptance tests. Do not infer production readiness from laboratory results.
- Check readability, meaningful captions, consistent terms and numbering, necessary rather than excessive code excerpts, and appendix cross-references. Check Word field generation in the actual document when possible. Marking and style recommendations must remain separate; do not invent stylistic deductions.
- Maintain the student's own voice: ask them to explain what they personally did, why, what changed, what evidence supports the claim, and what remains uncertain. Never generate assessed prose or disguise authorship.

## 3. Independent examination (only when explicitly permitted)
Strict by default. In a permitted review, actually invoke independent reviewers, without sharing their initial marks:
1. Rubric examiner: exact rules, introductory contents, listings, deductions and arithmetic.
2. Academic examiner: introduction, background, related work, alternatives, discussion, reflection and sources.
3. Technical examiner: requirements, architecture, design, implementation, correctness and reproducibility.
4. Evidence examiner: test plan, authentic results, coverage, stakeholders, appendices and manuals.
5. Compliance examiner: formatting and instructions, explicit deductions, cross-consistency and coverage.
Every criterion has a primary and secondary examiner. If independent tools are unavailable, label the assessment single-reviewer and do not claim agents ran.
6. Challenger: independently inspect initial evidence/marks and challenge both generous awards and unsupported deductions. Send objections to original examiners for a single evidence-backed rebuttal round. Chief examiner adjudicates each objection with reasons; preserve unresolved alternative scores. No voting, automatic averaging, or deliberately punitive low marks.

## 4. Exact scoring
- Apply the live rubric's bands and deductions, not a generic score or historical rubric. On a verified 0–5 raw scale, a criterion worth W weighted marks uses multiplier W/5. Never round individual rows prematurely.
- Use [score.py](score.py) for linear arithmetic on a complete ledger with expected IDs and maximum. Explicit row deductions and assessment-wide deductions are separate. Specify the precise official unit/basis; if ambiguous, compute alternative scenarios. Do not deduct the same defect twice unless separately and explicitly required by distinct rubric rules. Grade caps/nonlinear rules need an independent documented calculation.
- The [synthetic ledger](synthetic-ledger.json) is only a test fixture, never an OpsX grade. Run `python audit/rubric-auditor/score.py audit/rubric-auditor/synthetic-ledger.json`; expected subtotal 78, explicit overall deduction 5, final 73/100. Explain every human scoring judgment and uncertainty; calculator output does not prove claims.
- Never imply full marks are guaranteed. Highest-band conditions are targets and must be verified with real evidence.

## 5. Section-by-section loop
Before the next section: list official criterion IDs, highest-band conditions, current evidence and open applicable requirements. Ask the author to supply missing factual evidence or clarify decisions; only request genuine records. After the author independently edits, compare revisions, recheck each requirement and cross-reference, and mark remaining issues. Keep stable issue IDs. Update the planning register only with non-sensitive status; retain marks and detailed assessment evidence locally if authorized.

Use [SECTION-REVIEW.md](SECTION-REVIEW.md) for each review pass. If authorized, produce three separate local output files: rubric-audit-report.md, rubric-audit-scores.json (complete verified ledger plus results), and improvement-checklist.md. No target-derived output when authorization is absent. In both routes clearly distinguish recorded evidence from assumptions.
