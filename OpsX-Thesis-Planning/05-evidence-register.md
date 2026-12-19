# Evidence register

No evidence is considered verified just because a developer or document claims it. Record exact commit/tag and whether the result is observed, simulated, fixture-based or untested. Do not store credentials, customer details, raw private survey responses or unapproved internal artifacts in GitHub.

| ID | Evidence / source | Date or version | Owner / personal contribution | Verification | Permission / redaction | Report location |
|---|---|---|---|---|---|---|
| E-001 | University guide, assessment description, workbook (assessment folder) | guide 26 Nov 2026 | University | Original copies included | Private | Planning only |
| E-002 | OpsX README / master guide | Documented v3.2.0, 14 Dec | To establish | Initial documentation review only | Private repo; confirm | TBD |
| E-003 | OpsX test results and limitations | Documented v3.2.0 | To establish | Reported results, not independently rerun | Private repo; confirm | TBD |
| E-004 | Completed project proposal (8-page PDF) | Original 2026 proposal | Student | Original supplied and text inspected 19 Dec | Private original; redacted extracts only | Appendix 1.1, 1.3 |
| E-005 | Survey instrument and actual responses | Collection reported underway | Student | Not supplied here | Anonymize and obtain consent | TBD |
| E-006 | Previous report style examples | Pending | Student | Not supplied here | Confirm | Planning only |
| E-007 | Proposal Feedback Form (2-page PDF) | 13 Oct 2026 | Academic supervisor; student submission | Original supplied and text inspected 19 Dec | Private signed/identifiable original; verify signature and permission | Appendix 1.1–1.2 |
| E-008 | Proposal Acceptance Form (2-page PDF) | 14 Oct 2026 | Industry mentor; student submission | Original supplied and text inspected 19 Dec | Private signed/identifiable original; verify signature and permission | Appendix 1.1 |
| E-009 | Weekly journal: Week 1 | 2026 (week label) | Student | Original supplied and text inspected | Private original; redacted extract | Appendix 1.2 |
| E-010 | Weekly journal: Week 2 | 2026 (week label) | Student | Original supplied and text inspected | Private original; redacted extract | Appendix 1.2 |
| E-011 | Weekly journal: Week 3 | 2026 (week label) | Student | Original supplied and text inspected | Private original; redacted extract | Appendix 1.2 |
| E-012 | Weekly journal: Week 4 | 2026 (week label) | Student | Original supplied and text inspected | Private original; redacted extract | Appendix 1.2 |
| E-013 | Weekly journal: Week 5 | 2026 (week label) | Student | Original supplied and text inspected | Private original; redacted extract | Appendix 1.2 |

## Starting source index (private, not assessor-access proof)
- https://github.com/WaleedAlBalushi/OpsX/blob/main/docs/OPSX-MASTER-TECHNICAL-GUIDE.md
- https://github.com/WaleedAlBalushi/OpsX/blob/main/docs/COVERAGE.md
- https://github.com/WaleedAlBalushi/OpsX/blob/main/docs/testing/results.md
- https://github.com/WaleedAlBalushi/OpsX/blob/main/docs/product/limitations.md

Pin exact commits when recording final evidence. Reopen source and check current status. Distinguish repository documentation, code review, test records, independently observed execution and real production validation. The initial review did not run tests or inspect every file.

## Survey status
The student reports that a form has been prepared. No questionnaire or response dataset has been checked here. Before using the results, the student should confirm the purpose, timing, participant selection, consent, privacy, actual response count, limitations and whether the survey supports requirement elicitation, acceptance/usability evaluation, or both. Do not retroactively describe a post-development survey as pre-development elicitation. Keep raw identifiable responses outside Git.

## Appendix 1 primary evidence notes (19 December 2026)

Eight original PDFs were supplied by the report owner and are retained in the owner's private saved files. This public planning repository contains only a non-identifying register and paraphrased project evidence; never publish the contact details, signatures, student ID or raw signed forms. Retrieve originals by their document titles and weekly journal number when preparing Appendix 1. No third-party name is reproduced here.

| Evidence | Relevant pages | What it establishes / what it does not |
|---|---|---|
| E-004 original project proposal | 3–6 | Defines the operational assurance problem, six objective themes, eleven original requirements and planned deliverables. Original evaluation planned detection accuracy, detection time, ticket generation and recovery identification with BOTSv3 scenarios; planned measures are not achieved results. |
| E-007 academic feedback | 2 | Title approved without modification; project judged relevant, appropriately complex and broad. Summary needed the problem, technical solution, implemented features and evaluation method. Not final software acceptance. |
| E-008 industry acceptance | 2 | Form records positive answers about project title, proposed scope and required access with restrictions/alternatives. No narrative feedback. Dated 14 October; confirm signature visually from the private original. Approval of original scope is not blanket approval of later features. |
| E-009 Week 1 | 1–2 | Expected-versus-actual approach, mock-first design, MVP scoping and reported stakeholder clarification that management should address change approval and impact review, not merely reporting. |
| E-010 Week 2 | 1–2 | Reported feedback informed use of BOTSv3 in place of confidential production data and actual Splunk licence measurements rather than estimated event sizes. |
| E-011 Week 3 | 1–2 | Reported feedback: licence ownership and dedicated page, package-based setup, detailed change approvals, summary-first presentation; customer filters and grouped errors. Historical assertions (including MFA and browser/real-environment testing) must not be carried into the final implementation without independent evidence. |
| E-012 Week 4 | 1–2 | Read-only AWS visibility, clearer evidence-led interface and safe Unknown outcomes under missing permissions. This describes the historical read-only phase, not the later write-enabled platform. |
| E-013 Week 5 | 1–2 | Prototype-first interface redesign, reported review feedback, accessible status presentation, risk-based approvals for sensitive AWS actions and dry-run testing only at that stage. Not formal acceptance testing. |

Weekly reflections are the student's contemporaneous self-reports. They support elicitation and evolution, not independently verified final test outcomes or interview transcripts. The separately documented 27 September meeting record has not been supplied as an original here; obtain it if available. The refreshed technical ZIP is still awaited; the source project is reported at documentation commit ee5a0b8.
