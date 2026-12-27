# Design Reviewer – migration till GPT Byggaren 1.7.1

Datum: 2026-12-27. Källrevision: `d1020469af68a2c5db772ade75e0f4eab00e7f5a`. Tidigare release: v1.4.0; föreslagen release: v1.5.0.

- [x] Inventering: fem befintliga modulära domänskills, kontrakt, tester och separat Python-Engine.
- [x] Projektmodell: sex peer targets, runtime target contract 2, samma domänbeteende och explicit resursägarskap.
- [x] Motor: installerad originalmotor 1.7.1 efter godkänt självtest; projektets egen analyskod och selftest bevarade.
- [x] Sex distributioner: Chat, OpenAI Plugin, Claude Project, Claude Skills, Claude Plugin och OpenCode. Claude Plugin genererar `start` för de fem domänskillsen. Namn och ZIP saknar `gpt-`-prefix. Engine fallback länkas till exakt release.
- [x] Dokumentation och hygien: README, PROJECT, STATUS, plan, releasekonfiguration och registry uppdaterade; äldre migrationsdokument och 1.5-validerare bevarade som historik/domänregression. Äldre releasevalidatorer är inte aktuella CI-gates. Inga projektspecifika verktyg borttagna.
- [x] Lokal verifiering: kanonisk lint, nio strukturella evalfall, offline companion-tester, källhygien, bygg- och leveransvalidering, Skill-ägarskap, router, analysatorns exekvering, separat Engine självtest och SHA-256/exakt asset-set.

Chat använder det gemensamma `scripts/analyze_source_tree.py` med `scripts/lib/` i ZIP-roten; de installerbara Skills-paketen behåller lokala skript och beroenden. Policyreferenser är paketerade i respektive Skill. Ingen egentlig LLM-/live-MCP- eller Claude host-acceptans har genomförts; GitHub CI måste verifieras separat före merge/release.
