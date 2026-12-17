# Progress tracker

**Last updated: 17 December 2026 (Bahrain).**

## Resume here

- **Last drafting milestone:** Section 3.3.11 — Reporting and User Interface Implementation.
- **Next:** Section 3.4.1 — Testing Strategy and Test Plan.
- **Next action:** obtain the developer's testing evidence response (request below), then work through Section 3.4 in order.
- **Figure numbering:** the latest planned figure is Figure 45 (report preview). Start at 46 only after confirming that all preceding figures are in the Word document and correctly numbered.
- **Drafting progress:** the sections covering 55 of 100 weighted marks have been drafted, with Section 1.4 deferred; this is not a grade or a measurement of independently completed academic work.

This tracker records workplace report drafting and evidence collection against the university's structure. The current Word document has not been independently reviewed. The assessment guide's restriction on generative AI remains in force for any assessed thesis; permission is unresolved. See [assessment rules](01-assessment-rules.md). Do not treat drafts as approved academic work.

## Overall status

| Area | Marks | Drafting status | Next check |
|---|---:|---|---|
| Assessment rules | — | Reviewed | Confirm permitted assistance and current submission rules |
| Introductory contents | 5 | Deferred | Abstract after results; confirm applicable cover, declarations and acknowledgements |
| Listings | 5 | Deferred | Generate automatic contents, figures, tables and abbreviations |
| 1 Introduction | 5 | Drafted, except 1.4 | Complete description of report at end; verify objectives |
| 2 Background Work | 20 | Drafted | Check theory, technology choices, related work, market research and citations |
| 3.1 Requirements Engineering | 10 | Drafted | Verify elicitation evidence, original/final requirements and Appendix 8.1 |
| 3.2 Solution Design | 10 | Drafted | Verify diagram versions and links; Appendix 8.2 |
| 3.3 Implementation | 10 | Drafted | Confirm figures and code excerpts in Word; Appendix 8.3 |
| 3.4 Testing & User Documentation | 10 | NEXT | Obtain test evidence and distinguish actual, simulated and planned tests |
| 4 Discussion & Conclusion | 20 | Pending | Review results, objectives, limitations and personal reflections |
| References | 5 | Pending | Consolidate and personally verify APA references |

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

## Remaining work in order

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

- [ ] 8.1 Requirements elicitation: proposal, signed mentor acceptance, recorded SOC engineering findings and relevant reflections. Keep confidential records local; obtain permission before disclosure.
- [ ] 8.2 Detailed design: master architecture (`docs/diagrams/architecture/opsx-master-architecture.svg`), full ERDs, supporting workflows and diagrams. Cross-reference selected diagrams already in the main text.
- [ ] 8.3 Implementation: supporting source excerpts, configuration and deployment evidence, code paths and version references.
- [ ] 8.4 Testing: detailed test cases, requirements mapping, actual results and logs, with references to existing main-body figures.
- [ ] 8.5 Documentation: installation manual and user manual.

### Final preparation and review

- [ ] Complete 1.4, abstract (max 300 words), applicable introductory material and acknowledgements.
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

## Previous milestones

- 14 December: assessment review, planning structure, initial evidence guidance.
- 16 December: Introduction and Background Work drafted; Requirements Engineering started.
- 17 December: Requirements, Solution Design and Implementation drafting reached the end of 3.3.11; paused before Testing and User Documentation.

Update this tracker after each subsequent completed drafting section and record separately whether evidence has been verified in the actual Word document.
