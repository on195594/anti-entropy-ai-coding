# Tools, Prompts and Instructions

Read this reference when designing or trimming agent tools, structured LLM outputs, prompts, engineering docs, process gates, or skills.

- **Agent tools:** one responsibility, typed parameters, stable results and explicit errors; separate reads from writes; pass clients, clocks and user context explicitly. Results and errors sent to a model carry facts (values, verdicts, locations, gaps); behavioral guidance belongs in the prompt. When trimming, keep the facts and cut guidance where it is generated.
- **LLM output:** keep deterministic logic in code. Request structured decisions and validate them; don't infer semantics with regex. Split calls only when later inputs depend on earlier results or context runs out.
- **Docs, prompts and process gates:** give each rule one authoritative home; link instead of copying. State durable principles positively and calibrate authority to the model's ability; reserve prohibitions for high-risk actions. Put enforceable constraints in code or schemas. Keep a gate (approval tier, lock, mandatory ritual) only if it prevents a named, plausible failure at the project's scale.
- **Skills:** derive changes from real successes and failures. Check the description alone against matching and near-miss requests; separately compare outputs on the cases the change should improve.
