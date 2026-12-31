# AI documentation implementation playbook (illustrative template)
This practice template is not an employer document or historical deliverable. It contains no patient information.

## Plan
- Sponsor and clinician leads: establish scope, baseline, and desired workflow; verify vendor permissions and clinician review requirements.
- Pilot: use fictional examples; define acceptable note quality for evaluations, daily notes, progress and discharge notes. Compare documented findings with source; do not infer measurements or invent patient progress.
- Training: demonstrate prompt structure, clinician verification, and safe escalation. Give each clinician practice examples and a checklist.
- Rollout: track weekly training coverage, AI-assisted note rate, audited-note quality, user feedback, and issues. Define each metric denominator.
- Review: investigate declining quality or low adoption, assign issue owner and next step, escalate to vendor via authorized channels, and verify any reported resolution.
- Sustain: review new feature changes, maintain template versions and owner, refresh training, and collect improvement suggestions.

## Example issue log (template)
Issue | expected behavior | observed behavior | workflow impact | reproducibility | environment | priority | owner | status | verification
The log is a blank template. Do not enter patient names or records.

## Example safe prompt instructions
Use only provided clinical observations; flag missing fields; never fabricate strength, ROM, pain scores, response, timing or medical necessity. Require licensed clinician verification before signing. Use fictional examples in demonstrations.

## Illustrative 4-week implementation plan
| Phase | Deliverables | Accountable role | Exit criteria (examples) |
|---|---|---|---|
| Week 1: Discover | workflow map, baseline, stakeholder interviews, risk register | Sponsor + implementation lead | agreed scope and metric definitions, privacy and clinical oversight confirmed |
| Week 2: Configure & test | four note-type templates, fictional test scenarios, user acceptance testing (UAT) | Clinical lead + product support | 100% of critical test scenarios reviewed; unresolved critical issues blocked from pilot |
| Week 3: Pilot | training checklist, daily support log, sample quality audit | Clinical lead | example target: 90% pilot training completion; no unresolved critical quality issues |
| Week 4: Go-live & stabilize | rollout by cohort, issue escalation, weekly BI review | Implementation lead + clinic managers | sponsor approves outcomes against agreed baseline; handoff owner named |

## Illustrative RACI
Task | Sponsor | Implementation lead | Clinical lead | IT/vendor support | Clinic manager
--- | --- | --- | --- | --- | ---
Scope and success measures | A | R | C | C | C
Clinical prompt validation | I | C | A/R | C | C
UAT and issue triage | I | A | R | R | C
Training and adoption | I | A | R | C | R
Go-live approval | A | R | C | C | C
Stabilization and KPI review | I | A/R | C | C | R

R = responsible; A = accountable; C = consulted; I = informed. Adapt to actual governance.

## Example risk register
| Risk | Impact | Trigger | Mitigation / action |
|---|---|---|---|
| Unsupported clinical content | High | AI adds a finding not provided | Block note signing until clinician verification; escalate recurring defects |
| Low staff adoption | Medium | usage remains below agreed threshold | interview clinicians, coach note-type workflows, investigate usability issues |
| Technical access or workflow gap | High | critical workflow blocked | log reproducible steps without PHI; assign owner and escalation path; retest before release |
| Misleading score or denominator | High | KPI changes unexpectedly after launch | reconcile definitions with source and baseline; publish denominators and limitations |

## Portfolio presentation
Use the implementation plan and example risk register to discuss phases, dependencies, and measurable exit criteria. Explain which duties you actually performed in your clinic and which activities here are a new illustrative PM plan.
