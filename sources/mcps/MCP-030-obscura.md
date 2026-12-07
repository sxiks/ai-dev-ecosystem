---
id: MCP-030
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, https://github.com/h4ckf0r0day/obscura]
---

# Obscura

## Summary
Lightweight headless browser for AI agents written in Rust, with a built-in MCP server and a Chrome DevTools Protocol endpoint for Puppeteer and Playwright.

## At a Glance

| | |
|---|---|
| Category | MCP · Domain: Frontend; Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/h4ckf0r0day/obscura (reviewed at `12e818f`) |
| Documentation | https://github.com/h4ckf0r0day/obscura/tree/main/docs |
| Related ADRs | ADR-011 |
| Last review | 2026-12-07 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: MCP server over stdio (`obscura mcp`); the platform configures MCP servers | — |
| Claude Code | Fully Compatible | Documented, not tested: MCP server over stdio (`obscura mcp`); the platform configures MCP servers | — |
| Codex CLI | Fully Compatible | Documented, not tested: MCP server over stdio (`obscura mcp`); the platform configures MCP servers | — |
| Gemini CLI | Fully Compatible | Documented, not tested: MCP server over stdio (`obscura mcp`); the platform configures MCP servers | — |
| Grok Build | Fully Compatible | Documented, not tested: MCP server over stdio (`obscura mcp`); the platform configures MCP servers | — |

<details>
<summary>Details</summary>

## Key Features
- MCP server (stdio or local HTTP)
- CDP endpoint for Puppeteer and Playwright
- No Chromium process; screenshots and PDF export

## Limitations
- Stealth transport and anti-fingerprinting exist as separate build variants and features: use the standard (non-stealth) build only and respect each site's terms
- Feature support varies by build; not a full Chromium for browser testing
- The README promotes sponsored proxy providers and a hosted cloud: not used
- Performance figures are the author's, not measured

## Notes
License: Apache-2.0. Recorded as a reference in RPT-004 (2026-12-02) without a resource file; adopted by the maintainer on 2026-12-07. When to use: Obscura for light page reading and scraping by agents, especially on a light laptop (11 GiB); MCP-005 Playwright and MCP-014 Chrome DevTools for real browser tests. CDP server bound to 127.0.0.1 with a token when used.
</details>
