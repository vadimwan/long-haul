# Example brief

Goal: move the product docs (212 pages) from Docusaurus to Astro Starlight and ship them at docs-next.example.com.

Scope: content, components, search and redirects. Leave the marketing site and the API itself alone.

Done when: every page renders, the link check is green, Lighthouse is 95 or higher, and a preview is deployed. Stop there; design polish goes to backlog.md.

Permissions: open PRs and deploy previews. Do not merge to main or touch DNS; ask for both.

Your folder: work and clean up only inside ./work/pages-b. Never delete outside it.

Pinned inputs: copy the current component library and style guide into ./work/pages-b/pin at start and use that copy.

Reporting: append one line to ./work/pages-b/log.txt at every step and at least every 30 minutes. Ask a question only if the answer is a product decision missing from this brief, once, with the options and your recommendation. Decide technical questions yourself and log the decision.
