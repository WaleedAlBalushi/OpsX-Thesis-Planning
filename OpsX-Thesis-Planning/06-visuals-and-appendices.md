# OpsX appendix master plan

Approved by the report owner on 19 December 2026. This is the execution plan for supporting the workplace report against the supplied marking criteria. It does not certify a grade or override any academic submission restrictions. See [assessment rules](01-assessment-rules.md) and [marking checklist](03-marking-checklist.md). Keep this public planning file free of private source documents, personal data, secrets, security-sensitive configuration and raw test or survey records.

## Purpose and structure

The appendices provide complete, auditable evidence for the report without turning it into a duplicate of the source repository. Use five evidence packages and 19 grouped subsections, in the order below. Complete a whole appendix before moving to the next. Use the owner's numbered appendices 1–5; confirm mandatory numbering separately if the academic template applies. Begin after References with the heading Appendices and a short introduction, followed directly by Appendix 1, rather than a separate decorative divider page.

Status key: [ ] pending; [x] verified and inserted by the owner. A drafted subsection is not complete until evidence, captions, references, permissions and final document placement have been checked.

## Appendix 1 — Project Requirements and Stakeholder Evidence

Purpose: demonstrate where the requirements originated, why they changed and how they are traceable to the final scope. Supports the requirements engineering marking criterion, including elicitation methods, categorized functional/non-functional requirements, constraints, process and results.

### 1.1 Project Initiation and Approval
- [ ] Original proposal: context, problem, original objectives, scope, deliverables, requirements, evaluation intentions and relevant dates.
- [ ] Academic supervisor feedback and changes requested; industry's original proposal acceptance and scope. Distinguish approval of a proposal from acceptance of the final platform.
- [ ] Include relevant, permission-checked document extracts, with captions and references to originals. Do not publish signed forms, personal identifiers or contact details in the public repo.

### 1.2 Requirements Elicitation and Development
- [ ] Document actual elicitation methods: recorded stakeholder discussions, technical research/investigation, observations, prototype demonstrations and iterative feedback. State who participated by role, when supported, and distinguish contemporaneous records from later recollections.
- [ ] Use a findings table: evidence/date, method, operational finding or feedback, resulting requirement, implemented response or limitation.
- [ ] Use relevant weekly reflection extracts and recorded decisions to show evolution and reasons for additions, changes, removal and deferral.
- [ ] Clarify original approval versus later development scope. Do not present an informal discussion as a transcript or the post-development questionnaire as initial elicitation. No fabricated statements or approvals.

### 1.3 Requirements Specification and Traceability
- [ ] Map all original proposal requirements and objectives to the final scope, recording implemented, partial, deferred or unvalidated outcomes.
- [ ] Match final FR/NFR identifiers, users, priorities, measurable acceptance criteria and constraints to the main report. The reported specification has 17 FR and nine NFR; reconcile against the latest export, not obsolete evidence IDs.
- [ ] Provide an extended requirements traceability matrix (RTM): requirement, origin, main design section, implementation source, test evidence ID, result/coverage, limitation. Link to Appendices 2–4; avoid implying that design coverage proves validation.
- [ ] Confirm coverage of user types, data/permission boundaries, infrastructure limitations and evaluation scope. Note when priorities/targets were introduced during development rather than part of original approval.

Deliverables: approval and elicitation evidence extracts; requirements-development and scope-change tables; detailed RTM. All claims supported by actual source records.

## Appendix 2 — System Architecture and Design

Purpose: explain how the design can implement the requirements, with appropriate diagrams, technical reasoning and security controls. Supports the design marking criterion (methodology, algorithms, data structures, design choices and requirement coverage). Keep at least the required detailed design elements in the main body.

### 2.1 Complete System Architecture
- [ ] Comprehensive master architecture, end-to-end system lifecycle, deployment/container architecture and logical integration boundaries.
- [ ] Explain user roles, component responsibilities, backend/background processes, database, integration adapters, external services, communication paths and trust boundaries.
- [ ] Show how data flows from external monitoring sources through checks to operational results. Distinguish observation/read permissions from change-capable operations. Use an original, verified diagram and a brief accompanying explanation of arrows and control boundaries.
- [ ] Include relevant protocol/integration and deployment diagrams where they add detail. Verify readability at document page size; landscape pages or split views when needed.

### 2.2 Database and Application Design
- [ ] Full ERD and relevant schema/data relationship details; explain identifiers, customer scope, state, relationships and data integrity.
- [ ] Explain frontend/backend modularity, navigation, reusable UI components, operational status presentation, responsive/accessibility design and API boundaries.
- [ ] Architectural Decision Records (ADRs): decision, alternatives, justification, trade-off, implementation state and historical amendments. Do not invent acceptance or retrospectively rewrite the history of decisions.

### 2.3 Operational Workflows
- [ ] Include the main end-to-end assurance workflow, not only individual feature diagrams.
- [ ] Cover environment discovery/onboarding, proposed expectations and baseline approval, telemetry freshness and quality, ingestion/licence checks, Splunk system and scheduled-search monitoring, evidence freshness.
- [ ] Cover infrastructure discovery/visibility, problem lifecycle, correlation, investigation, cause hypotheses, maintenance/notifications, recovery verification, delivery verification and reporting.
- [ ] For key algorithms include inputs, rule/threshold, branches, outputs and boundary/error cases. Explain data structures and alternatives where relevant. Distinguish unavailable evidence from healthy or zero measurements.

### 2.4 Security and Operational Control
- [ ] Threat model/attack surface and security control mapping: identity, authorisation, customer scope, request protection, least privilege, secret management, audit integrity and separation of duties.
- [ ] Controlled operations workflow, risk-based policy and approvals, enforcement, execution, verification and change tracking. Distinguish operations with mandatory approvals from policy-authorised operations.
- [ ] Diagnostic workflow execution, failure handling and read-only boundaries.
- [ ] Backup architecture, encryption/key ownership, schedules, integrity verification and independent recovery. Separate supported recovery from unvalidated full migration or production availability claims.
- [ ] Reporting and evidence signing design, evidence limitations, review and redaction.

Deliverables: relevant full master and supporting diagrams with original source links, decision record summary, security diagram and control mapping. Reconcile any old Appendix 2 sub-section references in the report with the final four sections; use bookmarks/cross-references.

## Appendix 3 — Technical Implementation Evidence

Purpose: demonstrate how the design was built, with reproducible, versioned examples. Supports the implementation marking criterion. Keep at least the required detailed implementation elements in the main body; avoid reproducing the entire source tree.

### 3.1 Platform Foundation
- [ ] Repository structure, versioned technology dependencies, frontend/backend/database components, migrations and deployment pipeline.
- [ ] Component interactions, API interface, service/background processes, integration/onboarding mechanisms and connection verification. Reproducible setup examples and evidence of the actual environment, without disclosing credentials.

### 3.2 Operational Assurance
- [ ] Splunk connectivity, discovery, approved baseline management and scheduled checks.
- [ ] Log delivery and missing/late telemetry, data quality, ingestion thresholds/licence measurements, system and scheduled-search health.
- [ ] Rule evaluation, issue creation, correlation, investigations, evidence access, maintenance/notifications and recovery verification.
- [ ] Representative code extracts with a purpose, inputs/outputs, error/Unknown handling, pinned file/line references and corresponding diagram/test evidence.

### 3.3 Infrastructure and Engineering Operations
- [ ] AWS and supported Linux integrations, discovery, resource state, network relationships, cost and available security configuration. Explain permissions and visibility limits.
- [ ] Supported controlled changes: request, policy checks, approvals where applicable, operation execution, read-back verification and audit records.
- [ ] Diagnostic tools, permitted read-only searches and Workflow Studio execution, step results, branching, failure handling and test evidence. Do not claim untested branches were exercised.

### 3.4 Security, Recovery and Reporting
- [ ] Authentication, role-based authorisation, customer scope, credential protection, request guard and separation of monitoring/change permissions.
- [ ] Traceable approvals, append-only audit/activity records and integrity checks.
- [ ] Backup scheduling, encryption, integrity, recovery-key handling and independent retrieval; document unsupported or unvalidated cases.
- [ ] Report generation, evidence verification, signing, data masking and manual external-review safeguards.

### 3.5 Configuration and Supporting Scripts
- [ ] Deployment/container configuration, environment configuration examples using placeholders, installation and connection scripts, safe command usage.
- [ ] BOTSv3 laboratory replay and supported simulation scenarios; clearly state what the simulator cannot reproduce.
- [ ] Release/version history, baseline and later documentation/test revisions. Separate historical prototypes from current implementation. Clarify personal contribution and other contributors using verified evidence.

Deliverables: meaningful short source captures, command results, configuration examples, screenshots and reproducible technical explanations. Each extract includes filename, version/commit, relevant line range, what the logic does, why it matters and link to the corresponding original. Prefer code snippets or legible captures rather than pages of code; redact secrets and identifiers.

## Appendix 4 — Testing and Evaluation Evidence

Purpose: support reported outcomes with genuine, dated evidence and critical evaluation. Supports testing and user documentation criterion. Do not treat passing automated tests as proof of production readiness, formal acceptance, security against all threats or measured real-world detection accuracy.

### 4.1 Testing Methodology and Environment
- [ ] Test plan and layered methods; tools, environments, test data, participants/selection, safety and expected outcomes.
- [ ] Distinguish automated/isolated stacks, stand-ins, real-system laboratory observations, historical records and later questionnaires.
- [ ] Include laboratory architecture/simulation and describe reproducibility, constraints and unsupported fault scenarios.
- [ ] Record test date, exact baseline, command or procedure, environment, expected behavior and evidence source.

### 4.2 Technical Testing Evidence
- [ ] Detailed functional tests covering all supported FR, plus relevant NFR, mapped to IDs.
- [ ] Unit, integration, system/deployment, access controls, customer isolation, approval rules, audit integrity and dependency audit.
- [ ] Splunk telemetry/ingestion/health, AWS visibility and operations, failure/Unknown states, workflow runs and alternative branches where actually tested, backup/recovery and report verification.
- [ ] Performance, scalability, responsive interface and supported usability checks with exact evaluation boundaries.
- [ ] Keep release summaries, later reruns, archived observations and actual self-performed runs distinct. Use appropriate terminal captures and original logs; preserve failed tests, fixes and rerun outcomes. Do not aggregate overlapping counts or silently update historical results.
- [ ] Detailed test-case table: case ID, FR/NFR, scenario/preconditions, steps/command, expected, observed, result (pass/fail/partial/not tested), environment/date/version, evidence link and limitation. Record unavailable evidence as unavailable.

### 4.3 User Evaluation and Professional Feedback
- [ ] Document questionnaire purpose, timing, recruitment/background, consent, sample size and limitations. Include complete relevant questions and anonymized aggregate responses/charts.
- [ ] Quantify results using correct denominators; distinguish perceived usefulness, recommendation and hands-on use. Do not infer productivity gains or formal acceptance from survey ratings.
- [ ] Separate SOC Engineering informal demonstrations/feedback from survey data. Use verified themes and paraphrases; do not create quotes or name people.
- [ ] Discuss constructive suggestions and concerns alongside positive findings and improvement priorities.

### 4.4 Validation Summary
- [ ] Map requirements and original objectives to measured results and sources. Clearly identify actual, simulated, partially tested, failed and unvalidated scenarios.
- [ ] State whether target metrics were actually measured, sample scope, limitations and outstanding validation. Reserve claims of acceptance, detection accuracy, full restoration and production readiness for evidence that substantiates them.
- [ ] Record current known dependency findings and unresolved tests in approved private report evidence; do not present an earlier clean scan as a current security guarantee.
- [ ] Link the final RTM and evaluation summary to main-body conclusions; reconcile discrepancies.

Deliverables: traceable test case tables, dated result summaries, selected logs/screenshots, survey charts and qualitative synthesis, untested limitations and requirements/objective mapping.

## Appendix 5 — Installation and User Manuals

Purpose: provide two practical manuals allowing an authorised reader to install, configure, operate and maintain the supported system. Sections 5.1 + 5.3 form the installation/administration manual; 5.2 forms the user manual. Check any mandatory assessment-specific manual choices.

### 5.1 Installation and Configuration Manual
- [ ] Supported operating environment, minimum system resources, software dependencies, network/permissions prerequisites and supported versions.
- [ ] Repository access, installation procedure, configuration using placeholders, start/status/health verification and first administrator setup.
- [ ] Connect supported AWS, Splunk and Linux environments; identify whether a step requires local administrator/cloud permission and show expected successful verification.
- [ ] Explain safe installation troubleshooting and distinguish documentation-based steps from independently validated installation results.

### 5.2 SOC Engineering User Manual
- [ ] Explain navigation, user roles, dashboard and customer workspace.
- [ ] Customer/service configuration and baseline approval; telemetry, ingestion, system health and infrastructure views.
- [ ] Problem queue/investigation, evidence interpretation, maintenance, notifications, delivery verification.
- [ ] Supported operations and approval workflow, change history, Workflow Studio/diagnostic utilities, backups and reporting.
- [ ] For every task: prerequisites/role, numbered steps, relevant readable screenshots, expected outcome, status/error interpretation, escalation when appropriate. Avoid implying access to unsupported actions.

### 5.3 Administration and Maintenance Manual
- [ ] User administration, scoped permissions, integrations, credential/key handling and safe configuration.
- [ ] Health checks, logs, troubleshooting, updates/rollback, deployment maintenance and support boundaries.
- [ ] Backup configuration, schedules, integrity checks, recovery and independent retrieval procedures; flag destructive or downtime steps, approval requirements and unvalidated full environment migrations.
- [ ] Verify procedures against current official project guides; do not run destructive commands or modify real systems for screenshots without explicit authorization.

Deliverables: two complete manuals, stepwise task procedures, approved examples and screenshots, commands with execution context and expected results, and links to original guides.

## Hyperlink and evidence policy

- Every relevant source reference should be a meaningful hyperlink, not a vague "click here". Pair the link with a concise explanation or evidence extract.
- Prefer exact commit-pinned original project sources: repository file or original diagram, with line anchor when helpful. Generic link pattern: `https://github.com/<owner>/<repo>/blob/<commit>/<path>#L<first>-L<last>`. Verify the target and line numbers before insertion. Historical records use the appropriate tag/commit.
- For historical evidence, use the preserved copies under `docs/archive/` on the source repository's `main` branch rather than requiring readers to select an old tag. Mark archival copies as historical, not current implementation; record the archive's original version and verify the exact new path before adding a link.
- For test results, link original documentation, scripts and approved logs; identify dates, environment and version. Do not expose raw logs or security-sensitive material publicly.
- For proposal, approvals, meeting records, reflections and survey evidence, link only to authorised accessible copies; embed approved/redacted extracts or provide a private submission attachment when needed. Never publish names, signatures, student IDs, contact data or raw responses in this public repository. Private links must not be the sole proof.
- Use document bookmarks/Word cross-references for report sections, appendices, figures and tables. Reconcile old references after final grouping. Confirm all external and internal links work in the exported PDF for the intended reader.
- Verify captions and numbering from the latest document export. Continue the main report's sequential figure and table numbers using Word caption fields; update automatic lists and cross-references after insertion. Do not assume obsolete capture numbers. All figures and tables must be referred to near their placement and readable at print size.
- Evidence-first layout: select original diagrams, code, configurations, commands and screenshots that explain important functionality. Avoid needless duplicate images or code dumps. Label reconstructed/fixture screenshots and historical versions accurately.

## Execution workflow (repeat for each complete appendix)

1. Check the exact rubric expectations and relevant main-body sections, including existing references.
2. Identify all required evidence and current source versions; inspect the actual source. Reconcile actual implementation with documented/intended scope.
3. Record missing facts/questions; ask developer only for unresolved technical evidence; ask owner for primary evidence or confirmation of personal activities. Never invent results.
4. Prepare the full grouped appendix with tables, concise explanations, relevant original sources and hyperlinks. Keep language natural, professional and consistent with the owner's report; bold OpsX and meaningful key/technology terms where appropriate, without excessive visual noise.
5. Supply a capture checklist for every needed figure: exact source/command or page path, execution environment, steps, crop to retain, redact and caption. Make commands copyable; do not ask for unsafe/disruptive actions without separate approval.
6. Check factual accuracy, traceability, requirement coverage, permissions, source links, figure/table references and layout. State testing/evidence gaps and mark risks without inflating scores. All assessed authorship/AI restrictions remain in force; if applicable, use the plan as a permitted finding aid only with appropriate authorization.
7. Owner assembles/inserts the appendix and verifies original evidence. Track pending versus verified, inserted and reviewed cases; mark complete only after the actual document is checked.
8. Update the planning repository directly on main; do not create a new branch. Keep updates to non-sensitive planning, status and evidence labels. Store private evidence outside the public repository. If an update is blocked, report the blocker and do not bypass it.

## Evidence register template

| Evidence ID | Requirement/criterion | Evidence type | Source and version/date | Actual/Simulated/Partial/Unvalidated | Caption/placement | Permission and redactions | Link checked | Owner verified |
|---|---|---|---|---|---|---|---|---|
| TBD | TBD | TBD | TBD | TBD | TBD | TBD | No | No |

## Progress and final acceptance gates

- [ ] Appendices opening paragraph inserted.
- [ ] Appendix 1 completed and verified against requirements rubric.
- [ ] Appendix 2 completed; all 17 FR and nine NFR have design coverage; master workflow included; diagram sources verified.
- [ ] Appendix 3 completed; all significant implementation steps and supporting code/configuration evidence traceable.
- [ ] Appendix 4 completed; test cases/results traceable with actual/simulated/partial/unvalidated distinctions; feedback anonymized; limitations explicit.
- [ ] Appendix 5 completed; both manuals usable and supported by screenshots, commands and accessible original links.
- [ ] Compare Appendix 1 RTM against design, implementation, testing and main-body conclusions. Investigate every uncovered requirement/objective.
- [ ] Reconcile appendix numbers and internal references; update Word TOC, figure/table lists and page numbers; check captions, print readability, PDF navigation and hyperlinks.
- [ ] Verify consistent terminology, references, version/date labels, security/privacy redactions, personal contributions and limitations.
- [ ] Perform final evidence-based rubric review against official criteria and record weaknesses/actions. No guarantee of full marks.
- [ ] Owner approves final report and verifies all applicable submission rules.

Resume from the first incomplete evidence package; do not open several appendix drafts as competing versions. Record new decisions in the planning file and actual report; the public repo is a non-sensitive checklist, not storage for originals.
