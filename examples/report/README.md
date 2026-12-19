# Live report page

The page an agent keeps up to date during a long job. It lists every item with a verdict, sorted by latest change. Click a verdict count to filter, click a row to open its screenshots, live preview and logs.

![Report page with 5 items from the docs migration example](../../docs/report.png)

GitHub shows `report.html` as source code; it has to be served to run. Clone the repo and run:

```sh
cd examples/report && python3 -m http.server 3650
# open http://localhost:3650/report.html
```

`report.json` holds the 5 sample items from the [blind-run](../blind-run) scenario. The page reloads it every 30 seconds, so an agent only has to rewrite that file. The format is documented at the top of `report.html`, which is a copy of `skills/long-haul/assets/report.html`.
