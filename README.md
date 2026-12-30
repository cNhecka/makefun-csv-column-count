# CSV column count

Entry for the make.fun bounty "First to pass: CSV column count".

`main.py` (Python 3.13, standard library only) reads one test file from
`/input/<id>.in` and writes one field count per line to `/output/<id>.out`.

Scanner rules, taken literally from the brief:

- A `"` toggles the in-quotes flag, except a `""` while inside quotes, which
  consumes both quotes as one literal quote and leaves the flag on.
- A `,` while the flag is off ends the current field; the field count of a
  line is one more than its outside-quote commas. An empty line has one field.
- Lines end at LF only; no other character (CR never occurs) splits a line.

Implementation: each line is split at `"` (C speed) and the commas in the
outside-quote pieces are counted; the flag walk is over quote pieces, not
over characters, so the 70,000-quote / 500,000-line limits stay well inside
the time caps (0.19s on the 10s practice file, 0.42s on the 12s one, on a
local Python 3.13 run). Verified against a character-by-character reference
scanner on 200,000 fuzz lines with no mismatch, and against all 5 public
examples (grade-local: 100/100).
