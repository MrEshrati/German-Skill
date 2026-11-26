# TestDaF official-result interpretation

Result review: **2026-10-12**. Use the independent [result ledger](testdaf-result-source-ledger.md) for current rule/access provenance and its **2027-01-12** mutable-source deadline. Preserve earlier profile/research dates. This route interprets established issuer results; it does not grade a learner response or certify a mock.

## Establish the result before calculating

Record `digital` or `paper`, the four sections in order **reading, listening, writing, speaking**, result kind, source artifact/portal record, actual sitting date(s), and regular single-sitting, official combined digital or incomplete technical-defect provenance. Preserve reported facts separately from directly inspected/authenticated evidence. An offline checker cannot authenticate an artifact or verify a user assertion. A public guidance URL supports a rule, not the learner's score. If the certificate is unavailable, arithmetic is conditional on the reported values and must remain labelled unverified.

Eligible result values are established official TDNs **3, 4, 5** or the undifferentiated **below TDN 3** category, represented by `"<3"` in machine input; never manufacture TDN 0, 1 or 2. Missing evidence is distinct from that valid below-3 result. Current BVB7.3 permits an official partial certificate following an unassessable technical defect; retain its available section results but leave the full target unresolved, without imputing a learner failure or completing it by hand. [RESULT-C-03, RESULT-C-05]

Exclude practice accuracy, app scores, a coach's productive estimates, corrected transcripts and invented point conversions from official-result input. When both official levels and transformed points are supplied, any inconsistency requires checking the source record; do not select the more favourable representation. Cancellation, revoked artifact or unresolved authenticity cannot yield a verified language-evidence conclusion.

## Digital transformed-score boundary

The issuer assigns the same reported 0–20 scale to each section. Apply the published bands only to **officially reported transformed points**, never to the number or percentage of correct practice answers. [RESULT-D-01]

| Official transformed integer points | Reported category |
| --- | --- |
| 0–4 | below TDN 3 |
| 5–9 | TDN 3 |
| 10–15 | TDN 4 |
| 16–20 | TDN 5 |

The calculator's accepted point domain is integers 0–20, rejecting booleans, decimals, infinities, strings that pretend to be numbers and out-of-range values. This is a conservative implementation contract supported by the published table and integer public-example values, not a new official rule about every possible numeric representation. An unfamiliar official representation requires its reported TDN or issuer clarification; do not round it. Total points may be displayed as descriptive arithmetic only and cannot replace section minima. Public writing/speaking guidance supplies qualitative criteria without a runnable coach-to-point conversion. [RESULT-D-01, RESULT-S-03]

## Paper results and unavailable conversions

Accept established paper TDN results. Receptive raw maxima are reading30 and listening25; published possible minimum thresholds are reading TDN3:14/15/16, TDN4:20/21/22, TDN5:24/25/26; listening TDN3:10/11/12, TDN4:15/16/17, TDN5:19/20/21. Each actual form receives its own statistically determined thresholds. This checker deliberately provides **no paper raw-count conversion**, even when a learner selects a convenient minimum. Without applicable official form thresholds, report accuracy and uncertainty separately; do not import digital points. [RESULT-P-01]

## Regular, combined and incomplete artifacts

Regular results represent one sitting. The later combined service permits a provider-issued digital certificate using eligible digital sittings from November2025 onward, under one participant number within at most six months. Preserve the issued combined artifact and section-specific sitting sources/dates; the public combined image demonstrates those fields. The receiving university/institution independently decides acceptance. Paper, mixed-format, practice and do-it-yourself best-section profiles do not receive this exception. Do not treat a mock as multiple sittings or splice separate mock sections into one attempt. [RESULT-C-02, RESULT-C-04, RESULT-S-03]

Treat six-month eligibility as an issuer rule, not a universal 180-day computation. The current public guidance does not establish exact endpoint/month-end calculation. An offline provenance check can detect clear contradictions (pre-November2025, mixed formats, different participants, absent issued artifact); it cannot attest issuance, authenticity or uncertain marginal eligibility. Missing provenance yields an unresolved certificate conclusion even when all supplied numbers meet a preparation target.

## Four-section target and output contract

The default preparation comparison is each section **≥4**: `[4,4,4,4]` meets it; `[5,5,5,3]` does not. Save any chosen higher section minima separately from the default and preserve controlling institution requirements. When a requirement says at least two TDN5s with all others ≥4, represent **each≥4 AND count(section≥5)≥2**, without assigning named sections. A sum/average does not implement that rule. Alternative compensation requires a separately verified institutional rule beyond this default calculator. [RESULT-C-01, RESULT-C-05]

The separate checker validates section membership, value type/domain, supported format/result kind and target domain before a complete comparison. Target minima are integer3–5; absent/null result sections yield an incomplete report, while unknown/duplicate keys and malformed values are invalid. Mixed formats and unofficial practice cannot produce a full official result. Preserve available valid evidence in a scoped report; a missing section is neither zero nor automatically below3. An observed mandatory failure remains a failure even when another section is missing; otherwise an incomplete whole-target verdict stays unknown.

### Offline target and result journal

Open the [learner planner](../assets/testdaf-study-planner/index.html) and use **Mein TestDaF-Ziel** for a conditional comparison of recorded section TDNs. The default minimum is TDN 4 separately for Lesen, Hören, Schreiben and Sprechen. Preserve any explicit higher or other verified minima and optional unordered TDN 5 count. Save the chosen target, target date and requirement reference. Current provider guidance was rechecked on 2026-11-26 for these specific claims. [Result FAQ](https://www.testdaf.de/de/teilnehmende/mein-testdaf/faq/faq-ergebnisse-und-zertifikat/) · [RO-DT §4(3–4)](https://www.testdaf.de/fileadmin/testdaf/downloads/Dokumente/2004_06_25-RO_DT.pdf)

Enter the TDN from a single actual result record, including below TDN 3 or an absent value. For a declared official report or certificate, retain its personal document or portal reference and date. An actual partial certificate leaves the unreported section open. For an already issued combined digital certificate, retain its issuance date, separate section sitting dates and source. The journal checks obvious date and format contradictions and compares each selected profile independently. The browser accepts transcribed TDN values. Use the checker below for official transformed points or detailed combined provenance, and the issuer for the exact eligibility boundary. [Digital evaluation](https://www.testdaf.de/de/teilnehmende/der-digitale-testdaf/auswertung-des-digitalen-testdaf/) · [Paper evaluation](https://www.testdaf.de/de/teilnehmende/der-papierbasierte-testdaf/auswertung-des-papierbasierten-testdaf/) · [Technical-defect partial certificate, BVB 7.3](https://www.testdaf.de/de/agb/) · [Combined certificate guidance](https://www.testdaf.de/de/hochschulen/der-testdaf-und-hochschulen/verifikation-des-testdaf-zertifikats/)

Select the profile relevant to the next practice cycle. A known section below its chosen minimum is a planning priority, with any explicit learner/coach priority taking precedence. Keep the historical result and the actual practice evidence separately. The numerical comparison is conditional on the learner's entries. Verify authenticity, institution acceptance and current performance through the corresponding workflows. Export the local learner state and coaching handoff to resume the record later.

### Checker interface

Use `scripts/check_testdaf_results.py` separately from `score_b2.py`. Its API is `check_results(payload, *, as_of=None)`; the CLI reads JSON from a file or standard input. The following names are the supported schema, not additional provider requirements:

| Field | Accepted input and purpose |
| --- | --- |
| `format` | `digital` / `paper` |
| `evidence` | `official_certificate` / `official_report` / `learner_report`; reports remain assertions unless externally established; practice rejected |
| `score_kind` | `tdn` or `transformed`; transformed digital only |
| `results` | Object with `reading`, `listening`, `writing`, `speaking`, or four-entry list in that fixed order; integer TDN3–5 or `"<3"`, or transformed integers0–20; absent/null result sections incomplete |
| `targets` | Optional exact four-section object or four-entry fixed-order list, integer minima3–5, default4 each |
| `minimum_tdn5_sections` | Optional integer0–4 extra unordered TDN5 count, default0; retain its requirement source outside the calculator |
| `provenance` | Optional record described below; absence leaves only conditional numerical comparison |

For `provenance`, `record_kind` is `single_sitting`, `partial_official` or `combined_digital`; `source` is a nonblank actual artifact/report reference, not a scoring-guidance URL. Single/partial records have `sitting_date`. Combined input requires `evidence=official_certificate` and the actual issued combined source, plus `sittings` records with `date`, `format`, consistent `participant_ref` alias and `source`, and all four `section_sitting_dates` pointing to listed sittings. Preserve aliases rather than publishing personal participant identifiers. Known format/date/participant contradictions are unsupported provenance. The calculator records declared provenance and its calendar comparison convention; it does not determine issuer eligibility at uncertain six-month boundaries or authenticate anything.

Known public evaluation/FAQ/verification pages and illustrative certificate images cannot stand in for an individual result reference. A clearly excessive combined span is unsupported; the helper uses a conservative obvious-contradiction check at seven elapsed calendar months, rather than defining the issuer's six-month endpoint. This is not an alternative seven-month eligibility window. Exact and slightly exceeded calendar boundaries remain explicitly unapproved and require issuer confirmation. A declared partial official record leaves its unreported section unknown; filling all four values does not turn it into a regular or combined artifact.

The CLI is `python scripts/check_testdaf_results.py INPUT.json --as-of YYYY-MM-DD`, or use `-` for standard input. Duplicate JSON keys are rejected. `as_of` defaults to the execution date; pass the actual decision date explicitly where relevant. The helper reports its rule-review interval and marks an overdue comparison as historical pending source refresh; it performs no live verification, even within that interval.

For example, this is a **fictional conditional arithmetic case**, not an issued result or learner assessment:

```json
{
  "format": "digital",
  "evidence": "learner_report",
  "score_kind": "transformed",
  "results": {"reading": 10, "listening": 15, "writing": 16, "speaking": 9}
}
```

The normalized profile is `[4,4,5,3]`; speaking fails the default minimum even though other sections reach it. With no actual provenance, certificate and institution conclusions remain unresolved. For a genuine official record substitute its established evidence kind and traceable provenance; do not relabel a hypothetical example as official.

Report normalized section categories, each section's target and satisfied/unsatisfied status, any distribution constraint, completeness, artifact/provenance limits, and the recorded rule/source date. Keep **numerical target met**, **certificate provenance established**, **institution language-evidence requirement verified**, **one mock's performance** and **future readiness** as separate conclusions. Output does not assign an overall TDN, CEFR-C2 level, success probability or admission decision.

For a consequential institutional comparison load [university-language-requirements.md](university-language-requirements.md), reopen the exact programme/category/stage requirement and confirm acceptance of the actual regular/combined/partial artifact. Compare established certificate availability against the actual evidence deadline. Approximate three/six-week evaluation times do not establish a personal release date; unavailable exact schedule data leave the calendar unresolved. [RESULT-C-07, RESULT-X-01]

For simulation or predictive requests route to [testdaf-mock-protocol.md](testdaf-mock-protocol.md) and the TestDaF overlay in [readiness-decision-protocol.md](readiness-decision-protocol.md). The historical B2 calculator and its provider-specific scoring rules remain isolated.
