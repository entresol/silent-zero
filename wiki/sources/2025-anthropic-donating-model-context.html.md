# donating the Model Context Protocol to the Agentic AI Foundation

> MCP donated to the Agentic AI Foundation under the Linux Foundation, December 2025; vendor figures on adoption. report, full text.

Source · Anthropic 2025 · LLM reviewed · updated 2026-12-05 · https://silentzero.ooo/wiki/sources/2025-anthropic-donating-model-context.html

Anthropic, "Donating the Model Context Protocol and establishing the Agentic AI Foundation", announcement of 9 December 2025. [anthropic.com](https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation). Read in full, as saved by the pool on 23 October 2026; the saved page also carries a link to an August 2026 article that is not part of this source. The source is the vendor's own announcement.

## What it shows

- **The step.** Anthropic donates the [Model Context Protocol](https://silentzero.ooo/wiki/concepts/model-context-protocol.html.md) (MCP) to the Agentic AI Foundation (AAIF), a directed fund under the Linux Foundation, co-founded by Anthropic, Block and OpenAI, with support from Google, Microsoft, AWS, Cloudflare and Bloomberg. MCP joins goose by Block and AGENTS.md by OpenAI as founding projects.
- **Governance.** The announcement says MCP's governance model "will remain unchanged": maintainers keep prioritising community input and transparent decision-making.
- **Adoption, as the vendor counts it.** More than 10,000 active public MCP servers; adoption by ChatGPT, Cursor, Gemini, Microsoft Copilot and Visual Studio Code; deployment support from AWS, Cloudflare, Google Cloud and Microsoft Azure; 97 million or more monthly SDK downloads across Python and TypeScript; a directory of more than 75 Claude connectors.
- **The specification.** An official community-driven registry exists, and the release of 25 November 2025 introduced asynchronous operations, statelessness, server identity and official extensions.

## How

A company announcement; the figures are the company's own and no method for counting them is given.

## Limits

- The adoption figures come from Anthropic, one of the founders of the foundation, and are not independently checked in the text.
- Beyond one general sentence that open-source software is essential for a secure ecosystem, and the listing of server identity among the new features, the announcement gives no security analysis, audit or verification, and says nothing about what the foundation will do about security.
- The source dates the donation to 9 December 2025; whether the foundation's structure changed since then is not stated here.

## Against the wiki

- [Model Context Protocol](https://silentzero.ooo/wiki/concepts/model-context-protocol.html.md): **extends**. The page says Anthropic introduced MCP in November 2024; this source adds where it is hosted since December 2025 and the spec release of 25 November 2025, which includes server identity. The security sources on that page analyse earlier specification versions (the page's open questions), so this release is one a reader should check against them.
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md): **no change**.

## For Silent Zero

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md): **no change of state**. The paper cites this source for one sentence in Section 3: MCP has been governed by the Agentic AI Foundation under the Linux Foundation since December 2025. The announcement supports "donated to" and "under the Linux Foundation"; "governed by the Agentic AI Foundation" is slightly stronger, since the announcement also says the governance model stays unchanged. It has no bearing on the broker's guarantees.

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [Model Context Protocol](https://silentzero.ooo/wiki/concepts/model-context-protocol.html.md)
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md)
