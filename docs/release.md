# RH public release 0.1.0

**Beyond Definitional Equality in the Alpöge–Claude Height Comparison**

Arithmon is the collective citation author for the repository and note. The version is 0.1.0. The first-party software uses MIT, while the note and other original editorial material use CC BY 4.0. The citation file assigns the licenses to the respective works. [Citation metadata](../CITATION.cff) · [License scope](licensing.md)

The release packages P2 at `b0942046a7c33708d0f3e229e2441f9d086a0575`. Its PDF combines the P2 technical note, a set of links fixed to that commit and the updated bibliography. External verification entries describe the results published by their authors. The edition entries distinguish N20, N17 and N18. [Bibliography](bibliography.md)

## PDF build

Build from the repository root with Bash, Pandoc, pdfLaTeX and the TeX Gyre, PSNFSS, titling and standard LaTeX packages.

```sh
bash tools/build_release_pdf.sh
```

Pass an absolute path as the first argument to write a copy elsewhere. The checked build used Pandoc 3.7.0.2 and pdfTeX 1.40.28 from TeX Live 2025. The five-page A4 PDF includes the exact title, author, subject and clickable artifact links. Its metadata timestamp is the timestamp of the P2 evidence commit. Two builds with the same tools reproduced the same bytes.

PDF SHA-256 `85113e51f991c44ac54dc9138ffb14021c91a6f0fe5f9bc9571cfed75e502370`. [Technical-note PDF](../reports/P2-technical-note.pdf)

## Approval and version refs

At preparation the remote default is `agent/rh-height-provenance-p0`. The remote has neither `main` nor `v0.1.0`. After maintainer validation, recheck those refs, point `main` at the approved editorial commit and create an annotated `v0.1.0` tag on that commit. Verify both refs after publishing them. Confirm the desired GitHub default branch and repository description as part of that validation.

Suggested description for GitHub. Reproducible audit of the height comparison in the original Alpöge–Claude Lean submission.
