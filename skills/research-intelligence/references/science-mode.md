# Scientific questions: base profile or optional SPRUT Search

**Base:** no installation. Ask for a primary source and a location. A DOI is an identifier, not proof. If no documents or web tools are available, report the missing source instead of guessing.

**Science mode (opt-in):** for a terminal-enabled profile on a system with Git and uv, install the separately maintained companion once. This pins the tested source revision, does not change Hermes configuration and does not start a network listener. Choose this only if public online queries are allowed. The tool must be on the PATH visible to the agent, not just to your interactive shell.

```sh
uv tool install --python 3.12 "sprut-search[mcp] @ git+https://github.com/AlekseiUL/sprut-search.git@0c2c32de178662d3cff3bccb0c21107b548aff3a"
```

From the same terminal environment the agent uses:

```sh
sprut-search-call help research
sprut-search-call --brief research '{"question":"Which studies actually ran the FEniCS software?","limit":4,"budget_seconds":18}'
```

The second command performs a public search over local stdio MCP. A response with a gap is not a successful evidence check. Verify the primary link and location. To check **agent** use, ask in a new researcher chat: “Which study used FEniCS in its implementation? Show one passage in the original.” Look for an actual `research` tool/terminal call, a later primary-source check and a citation; a good web-only answer does not demonstrate SPRUT use. Native MCP is an alternative, not required; see the [upstream agent guide](https://github.com/AlekseiUL/sprut-search/blob/0c2c32de178662d3cff3bccb0c21107b548aff3a/docs/agents.md). For a dedicated uv tool installation, removal is `uv tool uninstall sprut-search`; the base researcher still works.

## Reproduce the plastic-mass check without a model

Open [Results, paragraph 2](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0281596#article1.body1.sec3.p2). Check the year, range, units and how the estimate was obtained: **2019; 1.1–4.9 million tonnes; model estimate**. A claim of the same number of *kilograms* is a thousandfold unit error.

If the companion is installed, try the disputed claim separately:

```sh
sprut-search-call --brief verify_claim '{"doi":"10.1371/journal.pone.0281596","claim":"The authors estimated that 1.1–4.9 million kilograms of plastic were afloat in 2019.","profile":"free-only"}'
```

**What was verified:** the profile installed in a prepared Hermes CLI; the pinned companion returned `insufficient` / `no_matching_statement` for this claim without a locator. With `"profile":"offline"` it reported `offline_metadata_only`. Neither verdict corrects the units; the correction above comes from the publisher. Live source responses may change.

**What was not verified:** a paired first-answer run (base vs. companion) did not produce model answers. There is no accuracy or speed comparison for this case. The example and offline checks can be used without a model-provider account.

## Worked example / Пример

**Which papers report the authors running Hermes Agent?**

- **Include / подходит:** the [PASB preprint, methods](https://arxiv.org/html/2607.10526v5#S4.SS0.SSS0.Px1.p1) reports experiments across Hermes Agent and OpenClaw. The [abstract](https://arxiv.org/abs/2607.10526v5) reports 1,600 tasks across the frameworks, not 1,600 for Hermes alone.
- **Exclude for this criterion / не подходит:** the [architectural comparison, methods](https://arxiv.org/html/2604.14228v3#Sx1.SSx1) reports a source-code comparison; that comparison is not a measured run of Hermes.
- **Unclear / неясно:** if the only available abstract mentions the software but does not describe who ran it or what they measured, leave that paper unresolved. Do not treat missing full text as a negative experiment.

В обычном режиме агент читает доступные первоисточники сам. Установка выше добавляет поиск по научным базам, но не обязательна. На вопрос о статьях проверьте, вызвал ли агент инструмент и открыл ли он нужное место. Если материал недоступен, укажите, что именно осталось неясно. Не передавайте личные данные, внутренние документы и неопубликованные результаты.
