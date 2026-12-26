# Organizing developer documentation

Separate a guided first use, a procedure, a lookup, and a design explanation
when mixing them makes readers hunt for an answer. The
[Diataxis framework](https://diataxis.fr/) describes these needs. One focused
page can be enough.

Group by reader question. Introduce concepts before readers need them, keep
recovery by the failing operation, and link independent variants or internals.
Keep examples together when they demonstrate how interfaces compose.

Use prose for cause and effect, bullets for independent conditions, and
ordered steps for a sequence. Put executable commands in fenced blocks under
task headings. Use tables for meaningful comparisons or compact lookups
such as option defaults. Long commands and explanations get lost in cells.

Before moving published pages, check inbound links, anchors, version access,
and redirect support. Update generated indexes at their source. Flag any
unverified redirects.

A working command can still be buried. Check whether the headings lead a
reader to setup, the action, and the expected result. For a review, identify
the specific passage and the change that would help the reader.
