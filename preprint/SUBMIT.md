# Preprint submission sheet

One manuscript (`propwrap_preprint.tex` -> `propwrap_preprint.pdf`) for every site. Only upload format and metadata differ.
Facts below are from each site's own help pages (fetched 2026-11-23). SSRN's help page returned 403, so SSRN is unconfirmed.

## Shared metadata (paste into every form)

- **Title:** propwrap: SI-native thermochemistry and first-cut sizing for liquid bipropellant rockets
- **Author:** Shanthosh K V, RV College of Engineering, Bengaluru, India
- **Keywords:** liquid rocket propulsion; propellant selection; specific impulse; chemical equilibrium; NASA CEA; Python
- **License:** CC BY 4.0 (default on EngrXiv; allowed on arXiv and Zenodo)
- **Code link:** https://github.com/shanthoshkv/propwrap
- **Abstract (<1920 chars, plain text for arXiv, no LaTeX):** copy from the PDF abstract, replacing math with plain text.
- **AI disclosure:** required or expected everywhere. See the manuscript section "Use of generative AI".

## Per site

| Site | Preprints? | Upload | Cost | Gate | Notes |
|---|---|---|---|---|---|
| **Zenodo** | Repository, not a preprint server. Type "Publication / Preprint" in the form (not confirmed from help pages) | PDF | free (not confirmed from pages) | none | DOI instantly. `CITATION.cff` / `.zenodo.json` supported for GitHub releases |
| **EngrXiv** | Yes, engineering preprints | PDF | free | moderator review, about 3 business days | Needs strong engineering link (yes). **AI policy: verbatim AI-generated text is unacceptable; failure to disclose is grounds for rejection** |
| **arXiv** | Yes, archive. Moderated, not peer-reviewed | **.tex source preferred** (plus .bbl or inline bibliography), or PDF. Never a PDF made from TeX | free | **endorsement for first-time submitters**, volunteer moderators can decline. Max 2 new submissions per month | Abstract limit 1920 chars. Full author names. Likely categories: physics.space-ph, physics.comp-ph, physics.flu-dyn. Generative AI use must be reported |
| **ResearchGate** | Not a preprint server. You add a publication page and full text | PDF | not confirmed | profile, you must be the author | Do after Zenodo, link the DOI |
| **SSRN** | Unconfirmed (page blocked) | PDF | unconfirmed | unconfirmed | Mostly social science and economics. Low priority for this topic |

## Order

1. Fill the `[Author to ...]` brackets and rewrite the text in your own words (see warning in chat).
2. Zenodo, for the DOI and instant public record.
3. EngrXiv and arXiv in parallel. arXiv needs an endorser. Request via the endorsement link in your arXiv account.
4. ResearchGate, linking the Zenodo DOI.
5. JOSS from about 2027-01-19, citing the preprint.

## arXiv upload checklist

- Upload `propwrap_preprint.tex` only (bibliography is inline, no figures). Let arXiv compile it.
- Do not upload the PDF. Do not include `.aux` or `.log`.
- License: CC BY 4.0.
