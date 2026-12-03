# zwSelene · LunaTV Source Aggregation

This branch maintains automatically refreshed third-party LunaTV/MoonTV source subscriptions. It does not modify the app binary or the default \`main\` branch.

## Subscription endpoints

After the first successful GitHub Actions run, use these raw URLs:

- **Base58 subscription (recommended for LunaTV-compatible clients):**
  \`https://raw.githubusercontent.com/qqzwqq/zwSelene/luna-source-aggregate/dist/merged.txt\`
- **Plain JSON configuration:**
  \`https://raw.githubusercontent.com/qqzwqq/zwSelene/luna-source-aggregate/dist/merged.json\`
- **Source health / aggregation report:**
  \`https://raw.githubusercontent.com/qqzwqq/zwSelene/luna-source-aggregate/dist/health-report.json\`

## Automation

GitHub Actions runs every six hours and can also be started manually from Actions → Update LunaTV Sources → Run workflow.

The aggregator:
1. Fetches the \`jin18.json\` (non-adult) feed from each configured upstream.
2. Validates the \`api_site\` structure and each API URL.
3. Merges entries and removes duplicate API URLs.
4. Writes plain JSON and Base58-encoded JSON subscriptions.
5. Preserves fetched upstream snapshots and reports upstream errors.

A failed upstream is reported and does not erase entries successfully fetched from the other feeds. If every upstream fails, published output is not overwritten.

## Important notes

- These are community-maintained third-party source lists, not official Selene or LunaTV services.
- A syntactically valid API URL is not a guarantee that the provider is online, playable, safe, or authorized to distribute its content. Playback availability can change independently.
- The aggregator does not proxy traffic, bypass access controls, or guarantee that every provider is reachable from every network.
- Upstream attribution is retained in \`sources/upstreams.json\` and \`dist/health-report.json\`. Respect upstream terms and applicable law.
- This branch currently publishes LunaTV-compatible \`api_site\` configuration. A Selene-native export requires confirming the exact backend schema before generating it; no incompatible format is fabricated.
