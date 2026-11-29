# CV (LaTeX)

Edit `cv.tex` and save. On this Mac, a LaunchAgent rebuilds
`../pdf/CV_ChaerinMin.pdf` automatically, including after logging back in.
The homepage CV link points to that stable filename. Publishing remains
your usual workflow; these scripts never run Git or push.

## Editing

`cv.tex` is a self-contained standard `article` document, with the preamble
and all content in one file. It uses ordinary paragraphs, `\section*`,
`itemize`, `\textbf`, and `\textit`. Line wrapping and pagination are automatic.

- Add a publication, award, or teaching entry with `\item`.
- `\datedline{description}{date}` places a wrapping description beside a date.
- `\institution{university}{date}` keeps the university with its following lines.
- A `\Needspace` before Education keeps the heading with its first entry.
- Edit the displayed Last updated date manually.
- Escape special characters such as `&`, `%`, and `_` with a backslash.

Compile with XeLaTeX or Tectonic. The current Mac uses Palatino Linotype
installed with Word; elsewhere the source falls back to TeX Gyre Pagella.
No proprietary font files are included in the repository.

## Local commands

From the repository root:

```sh
python3 cv/build.py           # build now
python3 cv/watch.py status    # inspect automatic building
python3 cv/watch.py stop      # stop and uninstall automatic building
python3 cv/watch.py install   # install/re-enable it
```

The installer downloads pinned Tectonic 0.17.0 from its official GitHub
release and verifies SHA-256. The installer targets Apple Silicon macOS.
Tectonic downloads any needed TeX packages on the first build.

A failed build keeps the last successful PDF. Errors are recorded in
`~/Library/Application Support/ChaerinCV/build.log`. The engine lives in
that directory's `bin/`; temporary builds and source fingerprints are outside
the repository. The original `../pdf/CV_ChaerinMin_260727.pdf` is retained.
