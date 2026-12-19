# Docs migration

Move the product docs (212 pages) from Docusaurus to Astro Starlight, keep every URL, ship behind docs-next.example.com, then switch DNS.

Repo: https://github.com/example/docs (CI on GitHub Actions). Started 05:14 today. Three workers run in parallel on two machines (laptop, buildbox).

- pages-a: guides + tutorials (104 pages)
- pages-b: API reference (108 pages)
- search: replace Algolia DocSearch with Pagefind

Done = all pages render, link check green, Lighthouse >= 95, preview deployed, DNS switch approved by the owner.
