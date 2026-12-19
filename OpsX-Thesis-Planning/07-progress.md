# Progress tracker

**Last updated: 19 December 2026 (Bahrain).**

## Resume here

- **Phase:** supporting appendices for the workplace report; main report prepared and owner reports listings completed.
- **Last reported milestone:** main Chapters 1–4, references, and front matter/listings prepared; the owner confirmed the table of contents, figures and tables. The final Word file and all cross-references have not yet been independently verified.
- **Next:** appendices opening page, then complete each numbered appendix in full. First obtain the original proposal/approval and requirements-elicitation evidence from the owner. See [appendix master plan](06-visuals-and-appendices.md).
- **Figure numbering:** recheck against the latest report export rather than older planned figure numbers.
- **Branch policy:** planning updates go directly to `main`; no new working branches. PR #1 is already merged into `main` and its branch has no unmerged commits.
- **Final checks:** owner must verify the final wording, Word layout, references, cross-chapter consistency and actual evidence before any completion claim.

This tracker covers the authorized workplace-report revision, not an assessed university thesis. Academic assessment restrictions remain unchanged for any academic submission. See [assessment rules](01-assessment-rules.md). Keep private report files, personal details, detailed assessment records, and confidential technical evidence outside this public repository.

## Appendix readiness (19 December 2026)

Developer refreshed the local evidence package to documentation commit `ee5a0b8` (same application code as tested commit `a16ffe5`); prior edition `8311087` retained as history. The 19 December results were cross-checked against the repository's testing documentation, not independently rerun here. Keep v3.2.0 release results separate from this post-release snapshot.

| Evidence package | Status | Next action |
|---|---|---|
| Opening page | Pending owner insertion | Use completed five-appendix structure. |
| Appendix 1 — Requirements and stakeholder evidence | Awaiting primary evidence | Obtain original proposal, signed approval, recorded meeting findings and authorized reflection extracts; align FR/NFR IDs with final report. |
| Appendix 2 — Architecture and design | Updated inventory supplied | Verify diagrams, security/threat model and corrected ADR history; implemented status is not historical approval. |
| Appendix 3 — Implementation | Inventory supplied | Pin code references; verify selected excerpts, personal contributions and reproducible configurations. |
| Appendix 4 — Testing and evaluation | Automated rerun recorded; real-environment gaps remain | 19 Dec recorded: 917 server, 132 web, 414 smoke, 68 AWS stand-in, 117 recovery, 49 + 10 diagnostics, 29 Splunk wrapper, 105 config reader and 64 file reader tests passed. Type/docs checks clean. Dependency audit identified an unresolved finding; do not claim zero vulnerabilities in latest snapshot. Lab results still empty; no measured detection accuracy, false-alarm rate or formal SOC acceptance. |
| Appendix 5 — Documentation | Guides exist; manual assembly pending | Prepare two manuals (installation/administration and SOC engineer/user), confirm required scope and verify steps; do not represent a fresh host installation or full recovery as proven unless evidenced. |

Developer reports all six documentation fixes completed and pushed to `main` at `ee5a0b8`; evidence package and dated outputs refreshed locally, original edition preserved. Owner has chosen to retain the dependency version for the report baseline; remediation and subsequent retesting remain open. Keep sensitive technical specifics and raw evidence in authorized private storage. Never publish private proposal/approval extracts, raw survey responses, credentials, customer identifiers or unapproved internal material in this public planning repo.

## Overall status

| Area | Marks | Drafting status | Next check |
|---|---:|---|---|
| Assessment rules | — | Reviewed | Confirm permitted assistance and current submission rules |
| Introductory contents | 5 | Prepared per owner's report | Verify final documents and applicable declarations |
| Listings | 5 | Owner reports completed | Verify automatic indexes, updated figure/table captions and abbreviation coverage |
| 1 Introduction | 5 | Prepared | Verify objectives against evaluation and final text |
| 2 Background Work | 20 | Prepared | Verify cited comparative claims and references |
| 3.1 Requirements Engineering | 10 | Prepared; Appendix 1 pending | Obtain primary elicitation/approval evidence and verify traceability |
| 3.2 Solution Design | 10 | Prepared; Appendix 2 pending | Verify diagrams, design decisions and requirements coverage |
| 3.3 Implementation | 10 | Prepared; Appendix 3 pending | Verify source paths, version references and personal contributions |
| 3.4 Testing & User Documentation | 10 | Prepared; Appendices 4–5 pending | Obtain case-level evidence, distinct test contexts, two manuals |
| 4 Discussion & Conclusion | 20 | Prepared | Verify objectives, claims and limitations against evidence |
| References | 5 | Prepared | Check completeness and APA formatting |

Drafted = content prepared in the conversation; not proof of insertion, accuracy, assessment compliance, acceptance or final completion.

## Section 3.3 drafting checklist

- [x] 3.3.1 Development Environment and Deployment
- [x] 3.3.2 Integration and Onboarding
- [x] 3.3.3 Telemetry and Baseline Assurance
- [x] 3.3.4 Laboratory Data Simulation
- [x] 3.3.5 Splunk Operations and License Monitoring
- [x] 3.3.6 AWS Infrastructure Monitoring
- [x] 3.3.7 Issue Detection and Investigation
- [x] 3.3.8 Controlled Operations and Workflow Automation
- [x] 3.3.9 Access Control and Audit Logging
- [x] 3.3.10 Backup and Disaster Recovery
- [x] 3.3.11 Reporting and User Interface Implementation

Latest evidence placements (confirm actual inclusion and readability in Word):

| Figure | Evidence |
|---:|---|
| 39 | Real draft Splunk Health and Telemetry Diagnostics workflow: completed test run, 1 OK, 0 warnings, 0 failures; both warning branches skipped |
| 40 | Authentication/customer-scope guard, `server/src/auth/guard.ts`, selected lines 85–103 |
| 41 | Change history, showing recorded successful and failed AWS API actions |
| 42 | Backup retention algorithm, `server/src/recovery/policies.ts`, lines 218–229 |
| 43 | Recovery & Portability, Activity & history, existing backup details |
| 44 | Report creation/signing, `server/src/assurance/report-documents.controller.ts`, lines 89–101 |
| 45 | Report preview and export options |

## Earlier drafting checklist (historical; now used for verification and revision)

### 3.4 Testing and User Documentation

- [ ] 3.4.1 Testing Strategy and Test Plan
- [ ] 3.4.2 Test Participants and Selection
- [ ] 3.4.3 Functional Testing and Results
- [ ] 3.4.4 Integration and Security Testing
- [ ] 3.4.5 User Acceptance and Usability Testing
- [ ] 3.4.6 Testing Limitations
- [ ] 3.4.7 User Documentation

Use the source project's [testing guide](https://github.com/WaleedAlBalushi/OpsX/blob/main/docs/testing/README.md), [release results](https://github.com/WaleedAlBalushi/OpsX/blob/main/docs/testing/results.md) and [lab validation guide](https://github.com/WaleedAlBalushi/OpsX/blob/main/docs/testing/lab-validation.md). Keep a requirements-to-tests map; put detailed expected/actual results, commands and logs in Appendix 8.4.

**Developer question pending (send or confirm response before writing detailed results):**

> For OpsX 3.2.0, provide the testing strategy, tools, environments and commands; latest test results with dates, commit references and raw logs; functional/integration test cases with expected and actual results; security testing evidence (roles, customer isolation, approval enforcement, audit integrity); backup/recovery tests; actual Splunk/AWS lab runs separated from fixtures and stand-ins; performance/scale results; bugs and fixes; recorded acceptance/usability tests and participants, if any; installation and user guides; relevant diagrams, code and screenshots. Mark completed versus planned tests. Do not run disruptive tests or change the live lab.

Confirmed from release documentation: the 13–14 December 2026 release 3.2.0 runs record 913 server unit tests, 132 web unit tests and 414 empty-installation smoke checks passed. The AWS operations suite records 68 checks against a stand-in; recovery results are carried forward from 3.0.0. These are recorded results, not a new run. Do not add counts from different suites/versions into a single test total unless overlap is ruled out. No full migration, real-world acceptance, penetration test or production readiness is established by these results. Obtain evidence of any claimed participant testing from the report owner; do not invent interview or survey results.

### 4 Discussion and Conclusion

- [ ] 4.1 System Functionality
- [ ] 4.2 Summary of Achieved Objectives
- [ ] 4.3 Project Issues
- [ ] 4.4 Legal, Ethical, Social and Professional Issues
- [ ] 4.5 Future Work
- [ ] 4.6 Synopsis of Experience
- [ ] 4.7 Conclusion

Use actual test outcomes and the author's own experience. Distinguish original mentor-approved scope from subsequent additions; no final SOC acceptance has been established.

### Appendices

- [ ] Appendix 1 — Requirements and stakeholder evidence.
- [ ] Appendix 2 — Complete architecture and design.
- [ ] Appendix 3 — Technical implementation evidence.
- [ ] Appendix 4 — Testing and evaluation evidence.
- [ ] Appendix 5 — Installation and user manuals.

Use the grouped subsections in the appendix master plan. Numbering follows the owner's report (Appendices 1–5), not the legacy template label 8.1–8.5; confirm any mandatory template numbering before academic submission.

### Final preparation and review

- [x] Prepare revised introduction including 1.4 (owner insertion and final layout pending).
- [ ] Verify abstract (max 300 words), applicable introductory material and acknowledgements.
- [ ] Verify APA references, hyperlinks, automatic table of contents, list of figures/tables and abbreviations.
- [ ] Cross-check the [marking checklist](03-marking-checklist.md) and original workbook. Verify each requirement is represented in design, implementation and testing.
- [ ] Review Word document for word count (planning limit 10,000, subject to official confirmation), clarity, original authorship, technical accuracy, figure numbering, privacy and unnecessary repetition.
- [ ] Verify final report against the actual release and the intended evidence. Confirm deadline and assessment requirements in Moodle if applicable.

## Evidence and factual safeguards for resuming

- Use the OpsX main branch and release 3.2.0. Prefer current code over older documents or prototype tags. Verify marking checklist and source before each section; ask developer specific questions where evidence is missing. No application repository changes from this workspace.
- Use meaningful figures and short code excerpts, with captions under figures/tables. Do not duplicate diagrams or screenshots between the main report and appendices. Prefer hyperlinks to exact source documentation for supporting detail.
- Actual lab replay is `~/opsx-lab/replay.py` on the Aster Finance lab server. It sends BOTSv3 events via HEC to `opsx_sim_live`; default 2 events/s; it cannot selectively stop one host or sourcetype. Group A lab scenarios are not runnable with the current simulator. Do not reuse archived simulator claims as current behaviour.
- Automatic issue correlation can group across customers; the earlier contrary documentation was corrected. Manual merges across customers are refused. Confirm Figure 5 uses the corrected diagram. The investigation screenshot shows a port 8089 timeout and Unknown, not proof of a customer outage.
- Routine backups and schedules may run without another approver; inclusion of secrets requires SOC lead/admin with password; downtime backups are skipped. Full environment migration has not been validated. Report masking needs manual review; a signed document does not prove that its findings are correct.
- Figure 39 only proves the successful draft workflow path; warning outputs were skipped. Figure 41 shows audit records of both failed and successful AWS calls, not proof that all attempted changes worked.
- No fabricated survey responses, interviews, stakeholder acceptance, test cases presented as executed, or claims of full marks. Raw evidence remains subject to verification. Keep customer identities, account details, credentials and recovery keys out of the planning repository.

## Final revision register

| Date | Area | Criterion | Text-level review | Outstanding verification |
|---|---|---|---|---|
| 18 December 2026 | 1.1–1.4 Introduction | C03 / workbook row 13 (5 marks) | All five content elements addressed: problem/rationale, approach, measurable technical and general objectives, solution-to-objectives relationship, report overview. Highest-band target met at draft-text level (provisional 5/5, not an awarded mark). | Owner insertion, exact objective alignment in Chapter 4, actual test-status traceability and final Word formatting. |

**C03 revision notes:** The original six objective themes are retained. Their completion/evaluation criteria are made observable and time-bound to the laboratory prototype. The general evaluation objective covers correctness and perceived operational usefulness. Acceptance criteria are not proof of achieved results or newly discovered original commitments. The introductory result summary is limited to documented release results. Real-environment, notification-delivery and recovery validation limits remain explicit; do not claim production readiness. Check the technical source and the supplied rubric again before each subsequent revision.

## Previous milestones

- 14 December: assessment review, planning structure, initial evidence guidance.
- 16 December: Introduction and Background Work drafted; Requirements Engineering started.
- 17 December: Requirements, Solution Design and Implementation drafting reached the end of 3.3.11; paused before Testing and User Documentation.

Update this tracker after each subsequent completed drafting section and record separately whether evidence has been verified in the actual Word document.
