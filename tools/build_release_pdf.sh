#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

output=${1:-reports/P2-technical-note.pdf}
title='Beyond Definitional Equality in the Alpöge–Claude Height Comparison'
p2='b0942046a7c33708d0f3e229e2441f9d086a0575'
artifacts="https://github.com/Arithmon/RH/blob/$p2"

# Use the timestamp of the P2 evidence commit for reproducible PDF metadata.
export SOURCE_DATE_EPOCH=1795857075
{
  # The Pandoc title block replaces the Markdown's first heading.
  tail -n +2 reports/P2-technical-note.md
  cat <<MARKDOWN

## Reproducibility artifacts

The links below are fixed to the P2 commit.

- [Audit report, decisions and edition crosswalk]($artifacts/reports/P2-report.md)
- [Source ledger, source hashes and theorem anchors]($artifacts/audit/p2-evidence.json)
- [Rank argument table]($artifacts/audit/p2-rank-arguments.tsv) and [producer status table]($artifacts/audit/p2-independence.tsv)
- [Lean term receipts]($artifacts/results/p2-terms.json) and [run record]($artifacts/results/p2-run.md)
- [Verifier]($artifacts/tools/verify_p2.py), [independent model review]($artifacts/reports/P2-independent-review.md) and [extract request]($artifacts/reports/P2-extract-request.md)

Original text © 2026 Arithmon contributors. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

MARKDOWN
  cat docs/bibliography.md
} | pandoc --from=markdown --shift-heading-level-by=-1 --pdf-engine=pdflatex \
      --pdf-engine-opt=-no-shell-escape --standalone --output="$output" \
      --metadata "title=$title" --metadata author=Arithmon \
      --metadata 'date=Version 0.1.0 · 2026' --metadata lang=en \
      --metadata 'subject=Conditional source-level analysis of the height comparison in the original Lean submission' \
      --metadata 'keywords=Lean, Riemann hypothesis, height comparison, proof audit' \
      --variable papersize=a4 --variable fontsize=11pt --variable geometry:hmargin=26mm --variable geometry:vmargin=20mm \
      --include-in-header=docs/release-pdf.tex --lua-filter=tools/release_pdf.lua --variable 'urlcolor=NavyBlue' \
      --variable colorlinks=true --variable 'linestretch=1.02'
