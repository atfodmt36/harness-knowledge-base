# ハーネス知識ベース

AI駆動開発における「ハーネス」関連の公開情報を、1情報1ファイルで整理した知識ベースです。
ハーネス／ハーネスエンジニアリング／仕様駆動開発／テスト駆動開発／ループエンジニアリング／自己改善ループ／ガードレール／コードレビュー／CI・CD／GitHub Actions／AI Slop／認知負荷／Hooks／日本語の可読性などを対象に、継続収集中です。

- 収録数: **297件**（リポジトリ 145件 / 別枠 152件）
- 最終更新: 2027-01-02
- 形式: 1エントリ = 1 Markdownファイル（frontmatter にタイトル・URL・カテゴリ・タグ・追加日）
- 要約は原文の転載ではなく独自に作成したものです。各エントリから元情報へリンクしています。

## カテゴリ別件数

| カテゴリ | 件数 |
| --- | ---: |
| 概念・基礎 | 74 |
| 実践・構築 | 46 |
| スキル・プレイブック | 61 |
| 検証・ガードレール | 55 |
| ループ・自律実行 | 28 |
| ツール・製品 | 33 |

## 構成

- `repositories/<カテゴリ>/` — 1リポジトリ = 1エントリのメイン枠
- `non-repo/<カテゴリ>/` — リポジトリのない概念・サービス利用・実践事例の別枠
- カテゴリフォルダ: concepts（概念・基礎）/ practice（実践・構築）/ skills（スキル・プレイブック）/ guardrails（検証・ガードレール）/ loops（ループ・自律実行）/ tools（ツール・製品）

## リポジトリ

### 概念・基礎（12件）

| タイトル | 元情報 | 追加日 |
| --- | --- | --- |
| [strongdm/attractor — ソフトウェアファクトリー用コーディングエージェントの自然言語仕様（NLSpec）](repositories/concepts/strongdm-attractor.md) | [リンク](https://github.com/strongdm/attractor) | 2026-12-26 |
| [shareAI-lab/learn-claude-code — Claude Code型ハーネスを0から作る17課の教材](repositories/concepts/shareai-lab-learn-claude-code.md) | [リンク](https://github.com/shareAI-lab/learn-claude-code) | 2026-12-25 |
| [ai-boost/awesome-harness-engineering — ハーネスエンジニアリング専門のAwesomeカタログ](repositories/concepts/ai-boost-awesome-harness-engineering.md) | [リンク](https://github.com/ai-boost/awesome-harness-engineering) | 2026-12-25 |
| [IsuruMaduranga/harness-engineering-101 — 第一原理からエージェントを組み立てる16章の書籍リポジトリ](repositories/concepts/isurumaduranga-harness-engineering-101.md) | [リンク](https://github.com/IsuruMaduranga/harness-engineering-101) | 2026-12-14 |
| [HsienW/gun-harness-engineering — 業務利用の観点で Harness と Runtime の責務境界を整理する知識ベース](repositories/concepts/hsienw-gun-harness-engineering.md) | [リンク](https://github.com/HsienW/gun-harness-engineering) | 2026-12-14 |
| [phuryn/mini-harness — 読んで学ぶための約1,400行の教育用ハーネス](repositories/concepts/phuryn-mini-harness.md) | [リンク](https://github.com/phuryn/mini-harness) | 2026-12-10 |
| [Gloriaameng/Awesome-Agent-Harness — LLMエージェントハーネス初の学術サーベイ公式リポジトリ](repositories/concepts/gloriaameng-awesome-agent-harness.md) | [リンク](https://github.com/Gloriaameng/Awesome-Agent-Harness) | 2026-12-10 |
| [microsoft/FreeHand — 判断をモデルに返す最小ハーネス。「殻は薄く」が frontier モデルで勝つ](repositories/concepts/microsoft-freehand.md) | [リンク](https://github.com/microsoft/FreeHand) | 2026-12-06 |
| [walkinglabs/learn-harness-engineering — ハーネスエンジニアリングを0から学ぶプロジェクト型無料コース](repositories/concepts/walkinglabs-learn-harness-engineering.md) | [リンク](https://github.com/walkinglabs/learn-harness-engineering) | 2026-11-29 |
| [github/awesome-copilot — Copilot用カスタムエージェント・指示・スキルの公式コミュニティ集](repositories/concepts/github-awesome-copilot.md) | [リンク](https://github.com/github/awesome-copilot) | 2026-11-25 |
| [hesreallyhim/awesome-claude-code — Claude Code 資源の手選カタログ](repositories/concepts/hesreallyhim-awesome-claude-code.md) | [リンク](https://github.com/hesreallyhim/awesome-claude-code) | 2026-11-25 |
| [ComposioHQ/awesome-claude-skills — スキル1,000超の実用カタログ＋実物同梱](repositories/concepts/composiohq-awesome-claude-skills.md) | [リンク](https://github.com/ComposioHQ/awesome-claude-skills) | 2026-11-25 |

### 実践・構築（16件）

| タイトル | 元情報 | 追加日 |
| --- | --- | --- |
| [zhu1090093659/spec_driven_develop — アーキテクチャ先行の仕様駆動開発ワークフロー（適応制御つき）](repositories/practice/zhu1090093659-spec-driven-develop.md) | [リンク](https://github.com/zhu1090093659/spec_driven_develop) | 2027-01-01 |
| [modu-ai/moai-adk — 計画→実装→実検証→独立レビュー→着地を1スキルで回すClaude Code用ADK（MoAI）](repositories/practice/modu-ai-moai-adk.md) | [リンク](https://github.com/modu-ai/moai-adk) | 2026-12-31 |
| [sdi2200262/agentic-project-management — Spec/Planを正本にPlanner・Manager・Workerが分担するAPM](repositories/practice/sdi2200262-agentic-project-management.md) | [リンク](https://github.com/sdi2200262/agentic-project-management) | 2026-12-23 |
| [adobe/ai-repo-harness-guide — Adobe公式のリポジトリハーネス実践ガイドと構築・点検スキル](repositories/practice/adobe-ai-repo-harness-guide.md) | [リンク](https://github.com/adobe/ai-repo-harness-guide) | 2026-12-23 |
| [open-kitty/spec-kitty — 仕様駆動開発をワークパッケージとworktree分離で回すCLI](repositories/practice/open-kitty-spec-kitty.md) | [リンク](https://github.com/open-kitty/spec-kitty) | 2026-12-22 |
| [nnguyenquangg/harness-engineering-kit — OpenSpec土台の仕様先行・3レビュアー・証拠付きドラフトPRキット](repositories/practice/nnguyenquangg-harness-engineering-kit.md) | [リンク](https://github.com/nnguyenquangg/harness-engineering-kit) | 2026-12-17 |
| [buildermethods/agent-os — コードベース規約を抽出・注入して仕様駆動開発の質を上げる仕組み](repositories/practice/buildermethods-agent-os.md) | [リンク](https://github.com/buildermethods/agent-os) | 2026-12-17 |
| [Gentleman-Programming/gentle-ai — 既存エージェントに記憶・ワークフロー・証拠を持たせる決定論的環境](repositories/practice/gentleman-programming-gentle-ai.md) | [リンク](https://github.com/Gentleman-Programming/gentle-ai) | 2026-12-17 |
| [ChrisWiles/claude-code-showcase — hooks・スキル・エージェント・Actionsを揃えた設定実例集](repositories/practice/chriswiles-claude-code-showcase.md) | [リンク](https://github.com/ChrisWiles/claude-code-showcase) | 2026-12-16 |
| [open-mercato/skills — 実製品から抽出した自律PR納品パイプライン（スキル74種）](repositories/practice/open-mercato-skills.md) | [リンク](https://github.com/open-mercato/skills) | 2026-12-12 |
| [gotalab/cc-sdd — 承認済み仕様を長時間自律実装へ変えるSDDハーネス（Kiro互換）](repositories/practice/gotalab-cc-sdd.md) | [リンク](https://github.com/gotalab/cc-sdd) | 2026-12-09 |
| [shanraisshan/claude-code-best-practice — Claude Codeの概念・実物・Tipsを網羅する実践リファレンス](repositories/practice/shanraisshan-claude-code-best-practice.md) | [リンク](https://github.com/shanraisshan/claude-code-best-practice) | 2026-12-04 |
| [thedotmack/claude-mem — セッションを越える永続メモリ（hooksで記録し圧縮して注入）](repositories/practice/thedotmack-claude-mem.md) | [リンク](https://github.com/thedotmack/claude-mem) | 2026-11-27 |
| [bmad-code-org/BMAD-METHOD — アジャイルチームを演じる最大級の方法論フレームワーク](repositories/practice/bmad-code-org-bmad-method.md) | [リンク](https://github.com/bmad-code-org/BMAD-METHOD) | 2026-11-25 |
| [github/spec-kit — GitHub公式の仕様駆動開発（SDD）ツールキット](repositories/practice/github-spec-kit.md) | [リンク](https://github.com/github/spec-kit) | 2026-11-25 |
| [Fission-AI/OpenSpec — 変更フォルダ単位の軽量SDD。「硬直より流動的」](repositories/practice/fission-ai-openspec.md) | [リンク](https://github.com/Fission-AI/OpenSpec) | 2026-11-25 |

### スキル・プレイブック（39件）

| タイトル | 元情報 | 追加日 |
| --- | --- | --- |
| [Leonxlnx/taste-skill — コーディングエージェントに「デザインの目」を与える反AIスロップ・スキル（Taste Skill）](repositories/skills/leonxlnx-taste-skill.md) | [リンク](https://github.com/Leonxlnx/taste-skill) | 2027-01-02 |
| [tt-a1i/archify — コードベースを検証済み対話図にするスキルとCIドリフトガード](repositories/skills/tt-a1i-archify.md) | [リンク](https://github.com/tt-a1i/archify) | 2027-01-01 |
| [JuliusBrussee/caveman — エージェントの発話と読み取りを圧縮してトークンとコストを下げるスキル＋ローカルプロキシ](repositories/skills/juliusbrussee-caveman.md) | [リンク](https://github.com/JuliusBrussee/caveman) | 2027-01-01 |
| [MengTo/Skills — 実作のランディングページ・ゲーム・映像から抽出した視覚表現SKILL.md集（DesignCode）](repositories/skills/mengto-skills.md) | [リンク](https://github.com/MengTo/Skills) | 2026-12-31 |
| [Leonxlnx/cinetic — コーディングエージェントにモーションデザインを監督させるスキル（Cinetic Studio）](repositories/skills/leonxlnx-cinetic.md) | [リンク](https://github.com/Leonxlnx/cinetic) | 2026-12-31 |
| [google-gemini/demolab — Geminiチーム自身のエージェントスキル集（ブラインド評価つき）](repositories/skills/google-gemini-demolab.md) | [リンク](https://github.com/google-gemini/demolab) | 2026-12-30 |
| [sickn33/agentic-awesome-skills — 4,000超のスキルカタログとエージェント自身による選択を担うAAS Core](repositories/skills/sickn33-agentic-awesome-skills.md) | [リンク](https://github.com/sickn33/agentic-awesome-skills) | 2026-12-30 |
| [nextlevelbuilder/ui-ux-pro-max-skill — エージェントにデザイン推論ルールを与えるUI/UXスキル](repositories/skills/nextlevelbuilder-ui-ux-pro-max-skill.md) | [リンク](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 2026-12-30 |
| [google/skills — Google製品・Google Cloud向けAgent SkillsのGoogle公式リポジトリ](repositories/skills/google-skills.md) | [リンク](https://github.com/google/skills) | 2026-12-30 |
| [alirezarezvani/claude-skills — 435スキルと137エージェントを13プラットフォームへ配るスキル集](repositories/skills/alirezarezvani-claude-skills.md) | [リンク](https://github.com/alirezarezvani/claude-skills) | 2026-12-28 |
| [tw93/Waza — エンジニアの習慣を8つのスキルにしたプレイブック集](repositories/skills/tw93-waza.md) | [リンク](https://github.com/tw93/Waza) | 2026-12-27 |
| [gemini-cli-extensions/conductor — Antigravity／Claude Code向け仕様駆動開発プラグイン](repositories/skills/gemini-cli-extensions-conductor.md) | [リンク](https://github.com/gemini-cli-extensions/conductor) | 2026-12-26 |
| [google/elephant-goldfish-model — コードを書く前に仕様を起草し、文脈ゼロのレビュアーに壊させるGoogleのEGMプラグイン](repositories/skills/google-elephant-goldfish-model.md) | [リンク](https://github.com/google/elephant-goldfish-model) | 2026-12-24 |
| [DrHazemAli/well-architected — 143スキルと決定論的チェック・ガードレールを備えたアーキテクチャ枠組み](repositories/skills/drhazemali-well-architected.md) | [リンク](https://github.com/DrHazemAli/well-architected) | 2026-12-24 |
| [synthesisengineering/synthesis-skills — 75スキルと4つのライフサイクルhooksを持つマルチハーネス用プラグイン](repositories/skills/synthesisengineering-synthesis-skills.md) | [リンク](https://github.com/synthesisengineering/synthesis-skills) | 2026-12-21 |
| [mdsmithaustin/pstack](repositories/skills/mdsmithaustin-pstack.md) | [リンク](https://github.com/mdsmithaustin/pstack) | 2026-12-21 |
| [heydamir/unslop — AI生成UIのSlopを検出して直すスキル](repositories/skills/heydamir-unslop.md) | [リンク](https://github.com/heydamir/unslop) | 2026-12-20 |
| [bamboo-nova/meiseki — AIが書いた日本語を「明晰さ」だけに振って削る明晰化スキル](repositories/skills/bamboo-nova-meiseki.md) | [リンク](https://github.com/bamboo-nova/meiseki) | 2026-12-18 |
| [revfactory/harness — ドメイン記述からエージェントチームとスキルを生成するメタスキル工場](repositories/skills/revfactory-harness.md) | [リンク](https://github.com/revfactory/harness) | 2026-12-16 |
| [DenisSergeevitch/agents-best-practices — プロバイダ中立のハーネス設計・監査スキル](repositories/skills/denissergeevitch-agents-best-practices.md) | [リンク](https://github.com/DenisSergeevitch/agents-best-practices) | 2026-12-13 |
| [diet103/claude-code-infrastructure-showcase — hookでスキルを自動発火させる本番実績インフラ集](repositories/skills/diet103-claude-code-infrastructure-showcase.md) | [リンク](https://github.com/diet103/claude-code-infrastructure-showcase) | 2026-12-09 |
| [DietrichGebert/ponytail — 「書かないコードが最良」と説く YAGNI ラダーのスキル](repositories/skills/dietrichgebert-ponytail.md) | [リンク](https://github.com/DietrichGebert/ponytail) | 2026-12-05 |
| [multica-ai/andrej-karpathy-skills — Karpathyの指摘を4原則の CLAUDE.md／スキルにした行動ガイドライン](repositories/skills/multica-ai-andrej-karpathy-skills.md) | [リンク](https://github.com/multica-ai/andrej-karpathy-skills) | 2026-12-05 |
| [obsidianmd/obsidian-skills — Obsidian公式のAgent Skills集（旧 kepano/obsidian-skills）](repositories/skills/obsidianmd-obsidian-skills.md) | [リンク](https://github.com/obsidianmd/obsidian-skills) | 2026-12-04 |
| [SylphAI-Inc/atskills — インストールせずパスで使う @skills プロトコルと参照実装](repositories/skills/sylphai-inc-atskills.md) | [リンク](https://github.com/SylphAI-Inc/atskills) | 2026-12-02 |
| [wshobson/agents — 1つのMarkdown源泉を7ハーネスへ配るプラグイン／エージェント／スキル集](repositories/skills/wshobson-agents.md) | [リンク](https://github.com/wshobson/agents) | 2026-11-28 |
| [GoogleChrome/modern-web-guidance — エージェントを最新のWeb標準へ寄せる公式スキル集](repositories/skills/googlechrome-modern-web-guidance.md) | [リンク](https://github.com/GoogleChrome/modern-web-guidance) | 2026-11-27 |
| [MaryCache/tsuzuri — 執筆意図と文機能つきで一文ずつ書かせる日本語執筆スキル＋閲覧アプリ](repositories/skills/marycache-tsuzuri.md) | [リンク](https://github.com/MaryCache/tsuzuri) | 2026-11-25 |
| [nanaism/yomiyasu — AI生成の日本語を自然な日本語へ推敲する Agent Skill](repositories/skills/nanaism-yomiyasu.md) | [リンク](https://github.com/nanaism/yomiyasu) | 2026-11-25 |
| [AnIT012/nihongo — AIの手直しを減らす日本語ガード（0トークン検査＋Hook＋個人ルール）](repositories/skills/anit012-nihongo.md) | [リンク](https://github.com/AnIT012/nihongo) | 2026-11-25 |
| [coji/natural-japanese — 仕事の日本語を読みやすく書く・直す Agent Skill（機械検出＋文脈判断）](repositories/skills/coji-natural-japanese.md) | [リンク](https://github.com/coji/natural-japanese) | 2026-11-25 |
| [android/skills — Google公式の Android 開発エージェントスキル集](repositories/skills/android-skills.md) | [リンク](https://github.com/android/skills) | 2026-11-25 |
| [addyosmani/agent-skills — DEFINEからSHIPまで、ライフサイクル全体を覆う本番級スキル26種](repositories/skills/addyosmani-agent-skills.md) | [リンク](https://github.com/addyosmani/agent-skills) | 2026-11-25 |
| [anthropics/skills — Anthropic公式の Agent Skills 実物と仕様・テンプレート](repositories/skills/anthropics-skills.md) | [リンク](https://github.com/anthropics/skills) | 2026-11-25 |
| [garrytan/gstack — CEOからQAまで、役割型スラッシュコマンドで作る仮想開発チーム](repositories/skills/garrytan-gstack.md) | [リンク](https://github.com/garrytan/gstack) | 2026-11-25 |
| [cursor/plugins（pstack）— Cursor公式プラグイン集と poteto の厳格ワークフロー](repositories/skills/cursor-plugins.md) | [リンク](https://github.com/cursor/plugins) | 2026-11-25 |
| [mattpocock/skills — プロセスに支配されない、小さく組み合わせる実務スキル集](repositories/skills/mattpocock-skills.md) | [リンク](https://github.com/mattpocock/skills) | 2026-11-25 |
| [affaan-m/ECC（旧 everything-claude-code）— エージェントハーネスのOSを自称する最大級ライブラリ](repositories/skills/affaan-m-everything-claude-code.md) | [リンク](https://github.com/affaan-m/everything-claude-code) | 2026-11-25 |
| [Superpowers（obra）— スキルで組み立てるエージェント開発方法論](repositories/skills/obra-superpowers.md) | [リンク](https://github.com/obra/superpowers) | 2026-11-25 |

### 検証・ガードレール（30件）

| タイトル | 元情報 | 追加日 |
| --- | --- | --- |
| [NVIDIA/NOCA — コンピュータ操作エージェントの安全な実行・実験のためのNVIDIA公式ツールキット](repositories/guardrails/nvidia-noca.md) | [リンク](https://github.com/NVIDIA/NOCA) | 2026-12-30 |
| [0xff-ai/ael — コードに結びついた機械検証可能な仕様言語AEL（Agentic Engineering Language）](repositories/guardrails/0xff-ai-ael.md) | [リンク](https://github.com/0xff-ai/ael) | 2026-12-27 |
| [chen9965/shift — 競合パッチを並列生成し独立テストで判定するArena型ハーネス](repositories/guardrails/chen9965-shift.md) | [リンク](https://github.com/chen9965/shift) | 2026-12-23 |
| [karlkfi/claude-bouncer — コマンド引数を読む5つのPreToolUseガード](repositories/guardrails/karlkfi-claude-bouncer.md) | [リンク](https://github.com/karlkfi/claude-bouncer) | 2026-12-22 |
| [pawelkiszczak/ai-skills — ハーネスの過剰な制約を監査するunhobble-harnessスキル集](repositories/guardrails/pawelkiszczak-ai-skills.md) | [リンク](https://github.com/pawelkiszczak/ai-skills) | 2026-12-20 |
| [backnotprop/plannotator — 計画と差分への注釈をエージェントへ返すレビュー面](repositories/guardrails/backnotprop-plannotator.md) | [リンク](https://github.com/backnotprop/plannotator) | 2026-12-20 |
| [WellDunDun/reins — トレースから学ぶ証拠駆動ハーネス検査CLI](repositories/guardrails/welldundun-reins.md) | [リンク](https://github.com/WellDunDun/reins) | 2026-12-19 |
| [flamehaven01/AI-SLOP-Detector — 「警告が消えた＝直った」を証明で切り分ける決定論的AI Slop検出器](repositories/guardrails/flamehaven01-ai-slop-detector.md) | [リンク](https://github.com/flamehaven01/AI-SLOP-Detector) | 2026-12-18 |
| [tillmeier/claude-code-guardrails — 実害から作った事故由来ガードレールhooksと納品ループ](repositories/guardrails/tillmeier-claude-code-guardrails.md) | [リンク](https://github.com/tillmeier/claude-code-guardrails) | 2026-12-17 |
| [alfredosdpiii/loki — LLMを使わない決定論的な書き込み時AI Slop防止ガードレール](repositories/guardrails/alfredosdpiii-loki.md) | [リンク](https://github.com/alfredosdpiii/loki) | 2026-12-17 |
| [evilmartians/lefthook — Gitフックとエージェントhooksを1つのYAMLで束ねるフックマネージャ](repositories/guardrails/evilmartians-lefthook.md) | [リンク](https://github.com/evilmartians/lefthook) | 2026-12-15 |
| [jrenaldi79/harness-engineering — 機械的強制に寄せた Claude Code プラグインと20超の実践マップ](repositories/guardrails/jrenaldi79-harness-engineering.md) | [リンク](https://github.com/jrenaldi79/harness-engineering) | 2026-12-14 |
| [PromptPartner/agentsmith — 「完了の前に証明を」検証レシート型ハーネス](repositories/guardrails/promptpartner-agentsmith.md) | [リンク](https://github.com/PromptPartner/agentsmith) | 2026-12-12 |
| [intuit/NightFalcon — IntuitとOpenAIが公開した9フェーズのセキュリティレビュー・ハーネス](repositories/guardrails/intuit-nightfalcon.md) | [リンク](https://github.com/intuit/NightFalcon) | 2026-12-06 |
| [pbakaus/impeccable — デザインの AI Slop を決定論的ルールで検出するスキル＋hook＋CI](repositories/guardrails/pbakaus-impeccable.md) | [リンク](https://github.com/pbakaus/impeccable) | 2026-12-05 |
| [textlint-ja/textlint-rule-preset-ai-writing — AIっぽい日本語を機械検出する textlint プリセット](repositories/guardrails/textlint-ja-textlint-rule-preset-ai-writing.md) | [リンク](https://github.com/textlint-ja/textlint-rule-preset-ai-writing) | 2026-12-02 |
| [alexfazio/plankton — 編集のたびに整形・Lint・型チェックを強制する書き込み時品質ゲート](repositories/guardrails/alexfazio-plankton.md) | [リンク](https://github.com/alexfazio/plankton) | 2026-12-01 |
| [minorun365/claude-code-japanese-guard — 応答が英語になったら日本語で書き直させる Stop hook](repositories/guardrails/minorun365-claude-code-japanese-guard.md) | [リンク](https://github.com/minorun365/claude-code-japanese-guard) | 2026-12-01 |
| [karanb192/claude-code-hooks — テスト済み hooks 22プラグインのマーケットプレイス（安全・コスト・可観測性）](repositories/guardrails/karanb192-claude-code-hooks.md) | [リンク](https://github.com/karanb192/claude-code-hooks) | 2026-11-30 |
| [cloudflare/security-audit-skill — 独立検証つき6フェーズで回すセキュリティ監査スキル](repositories/guardrails/cloudflare-security-audit-skill.md) | [リンク](https://github.com/cloudflare/security-audit-skill) | 2026-11-30 |
| [netresearch/agent-harness-skill — リポジトリをagent-readyにする検証優先のハーネス導入スキル](repositories/guardrails/netresearch-agent-harness-skill.md) | [リンク](https://github.com/netresearch/agent-harness-skill) | 2026-11-29 |
| [openai/codex-security — 脆弱性を見つけ、検証し、修正まで担う OpenAI 公式セキュリティエージェント](repositories/guardrails/openai-codex-security.md) | [リンク](https://github.com/openai/codex-security) | 2026-11-28 |
| [NVIDIA/SkillEvaluator — スキルが本当に効くかを3段で測る公式評価フレームワーク](repositories/guardrails/nvidia-skillevaluator.md) | [リンク](https://github.com/NVIDIA/SkillEvaluator) | 2026-11-27 |
| [NVIDIA/SkillSpector — エージェントスキル導入前のセキュリティスキャナ](repositories/guardrails/nvidia-skillspector.md) | [リンク](https://github.com/NVIDIA/SkillSpector) | 2026-11-26 |
| [alibaba/open-code-review — 決定論的パイプライン×LLMエージェントのハイブリッド・コードレビュー](repositories/guardrails/alibaba-open-code-review.md) | [リンク](https://github.com/alibaba/open-code-review) | 2026-11-26 |
| [kenryu42/copilot-safety-net（CC Safety Net）— 破壊的コマンドを PreToolUse で意味解析して止める安全網](repositories/guardrails/kenryu42-copilot-safety-net.md) | [リンク](https://github.com/kenryu42/copilot-safety-net) | 2026-11-25 |
| [disler/claude-code-hooks-mastery — Claude Code hooks 全13イベントの実装リファレンス](repositories/guardrails/disler-claude-code-hooks-mastery.md) | [リンク](https://github.com/disler/claude-code-hooks-mastery) | 2026-11-25 |
| [cdrcthv/deslop — AI Slop を PR に届く前に止めるエージェントスキル](repositories/guardrails/cdrcthv-deslop.md) | [リンク](https://github.com/cdrcthv/deslop) | 2026-11-25 |
| [stryker-mutator/stryker-js — mutation testing でテストの質を測る（Stryker）](repositories/guardrails/stryker-mutator-stryker-js.md) | [リンク](https://github.com/stryker-mutator/stryker-js) | 2026-11-25 |
| [microsoft/playwright — E2Eテスト基盤＋エージェント向け MCP / CLI](repositories/guardrails/microsoft-playwright.md) | [リンク](https://github.com/microsoft/playwright) | 2026-11-25 |

### ループ・自律実行（17件）

| タイトル | 元情報 | 追加日 |
| --- | --- | --- |
| [bytedance/deer-flow — ByteDanceの長時間SuperAgentハーネス（DeerFlow 2.0）](repositories/loops/bytedance-deer-flow.md) | [リンク](https://github.com/bytedance/deer-flow) | 2027-01-02 |
| [HKUDS/DeepCode — Goal検証とループエンジニアリングを備えたオープンなエージェントコーディング基盤](repositories/loops/hkuds-deepcode.md) | [リンク](https://github.com/HKUDS/DeepCode) | 2026-12-29 |
| [open-gsd/gsd-pi — GSDの現行系、計画・実装・検証を回すローカルファーストなコーディングエージェント](repositories/loops/open-gsd-gsd-pi.md) | [リンク](https://github.com/open-gsd/gsd-pi) | 2026-12-26 |
| [code-yeongyu/oh-my-openagent（OmO）— キーワード一つでエージェント群をグラフ実行するOpenCode系ハーネス](repositories/loops/code-yeongyu-oh-my-openagent.md) | [リンク](https://github.com/code-yeongyu/oh-my-openagent) | 2026-12-25 |
| [omnigent-ai/omnigent — 複数ハーネスを束ねるオープンソースのメタハーネス](repositories/loops/omnigent-ai-omnigent.md) | [リンク](https://github.com/omnigent-ai/omnigent) | 2026-12-18 |
| [dsifry/metaswarm — 自己学習する多エージェント編成フレームワーク（TDD強制・品質ゲート付き）](repositories/loops/dsifry-metaswarm.md) | [リンク](https://github.com/dsifry/metaswarm) | 2026-12-17 |
| [Chachamaru127/claude-code-harness — Plan→Work→Reviewの自律サイクルで回す日本発の開発ハーネス](repositories/loops/chachamaru127-claude-code-harness.md) | [リンク](https://github.com/Chachamaru127/claude-code-harness) | 2026-12-16 |
| [NousResearch/hermes-agent — 経験からスキルを自作・改善する自己改善ループ内蔵エージェント](repositories/loops/nousresearch-hermes-agent.md) | [リンク](https://github.com/NousResearch/hermes-agent) | 2026-12-15 |
| [kurone-kito/idd-skill — Issue駆動でIssueが閉じるまで回し続けるループエンジニアリング・キット](repositories/loops/kurone-kito-idd-skill.md) | [リンク](https://github.com/kurone-kito/idd-skill) | 2026-12-13 |
| [google-research/rrsi — ハーネス自体を正則化つきで再帰的に自己改善する Google Research の実装](repositories/loops/google-research-rrsi.md) | [リンク](https://github.com/google-research/rrsi) | 2026-12-07 |
| [SalesforceAIResearch/computewise — GPU実験の無駄を削る実行ハーネスとベンチマーク](repositories/loops/salesforceairesearch-computewise.md) | [リンク](https://github.com/SalesforceAIResearch/computewise) | 2026-12-03 |
| [google-research/harness2 — モデルの重みを固定したままハーネス自体を再帰的に改善するフレームワーク](repositories/loops/google-research-harness2.md) | [リンク](https://github.com/google-research/harness2) | 2026-11-30 |
| [cobusgreyling/loop-engineering — ループエンジニアリングの実践パターン集とCLI（loop-audit／init／cost）](repositories/loops/cobusgreyling-loop-engineering.md) | [リンク](https://github.com/cobusgreyling/loop-engineering) | 2026-11-29 |
| [Tencent/LoopForge — LOOP（SOP）でコーディングエージェントの納品を再現可能にする自己ホスト基盤](repositories/loops/tencent-loopforge.md) | [リンク](https://github.com/Tencent/LoopForge) | 2026-11-28 |
| [ruvnet/ruflo（旧 Claude Flow）— スウォーム編成と自己学習メモリを持つメタハーネス](repositories/loops/ruvnet-ruflo.md) | [リンク](https://github.com/ruvnet/ruflo) | 2026-11-25 |
| [Yeachan-Heo/oh-my-claudecode — チーム前提のマルチエージェント編成レイヤー](repositories/loops/yeachan-heo-oh-my-claudecode.md) | [リンク](https://github.com/Yeachan-Heo/oh-my-claudecode) | 2026-11-25 |
| [open-gsd/gsd-core — コンテキスト劣化に抗うフェーズループ型SDD（旧 GSD）](repositories/loops/open-gsd-gsd-core.md) | [リンク](https://github.com/open-gsd/gsd-core) | 2026-11-25 |

### ツール・製品（31件）

| タイトル | 元情報 | 追加日 |
| --- | --- | --- |
| [langchain-ai/deepagents — LangChain公式の「電池同梱」エージェントハーネス（Deep Agents）](repositories/tools/langchain-ai-deepagents.md) | [リンク](https://github.com/langchain-ai/deepagents) | 2027-01-02 |
| [xai-org/grok-build — SpaceXAI公式のコーディングエージェントハーネス／TUI（Grok Build）](repositories/tools/xai-org-grok-build.md) | [リンク](https://github.com/xai-org/grok-build) | 2027-01-02 |
| [1jehuang/jcode — Rust製の高性能コーディングエージェントハーネス（共有デーモン＋Swarm協調）](repositories/tools/1jehuang-jcode.md) | [リンク](https://github.com/1jehuang/jcode) | 2027-01-02 |
| [can1357/oh-my-pi — IDE（LSP/DAP）を配線したコーディングエージェントハーネス（omp）](repositories/tools/can1357-oh-my-pi.md) | [リンク](https://github.com/can1357/oh-my-pi) | 2027-01-01 |
| [yetone/alma — 複数エージェントの要対応を一望するAIエージェントハーネス兼herdr GUIクライアント](repositories/tools/yetone-alma.md) | [リンク](https://github.com/yetone/alma) | 2026-12-31 |
| [czlonkowski/n8n-mcp — AIアシスタントにn8nワークフローの構築・検証・テストを操作させるMCPサーバー](repositories/tools/czlonkowski-n8n-mcp.md) | [リンク](https://github.com/czlonkowski/n8n-mcp) | 2026-12-31 |
| [ccch1mneyyy/dsh-Go — DeepSeek Harness等のエージェントをスマートフォンで動かしPCを遠隔操作するモバイルクライアント](repositories/tools/ccch1mneyyy-dsh-go.md) | [リンク](https://github.com/ccch1mneyyy/dsh-Go) | 2026-12-30 |
| [wangle201210/ai-review](repositories/tools/wangle201210-ai-review.md) | [リンク](https://github.com/wangle201210/ai-review) | 2026-12-30 |
| [getpaseo/paseo — 複数コーディングエージェントを並行編成するエージェント開発環境](repositories/tools/getpaseo-paseo.md) | [リンク](https://github.com/getpaseo/paseo) | 2026-12-29 |
| [pingdotgg/t3code — Claude CodeやCodexをどの端末からでも操るオープンソースの制御面](repositories/tools/pingdotgg-t3code.md) | [リンク](https://github.com/pingdotgg/t3code) | 2026-12-29 |
| [stablyai/orca — 自分のサブスクリプションでエージェント艦隊を回すADE（Agent Development Environment）](repositories/tools/stablyai-orca.md) | [リンク](https://github.com/stablyai/orca) | 2026-12-29 |
| [KnowifyLab/Understand-Anything — コードベースを対話型知識グラフ化するマルチエージェントプラグイン](repositories/tools/knowifylab-understand-anything.md) | [リンク](https://github.com/KnowifyLab/Understand-Anything) | 2026-12-28 |
| [vercel-labs/agent-desktop — OSアクセシビリティツリーでデスクトップアプリを操作するComputer Use CLI](repositories/tools/vercel-labs-agent-desktop.md) | [リンク](https://github.com/vercel-labs/agent-desktop) | 2026-12-27 |
| [truefoundry/trueforge — LLMを働くエージェントにするオープンソース実行ハーネス](repositories/tools/truefoundry-trueforge.md) | [リンク](https://github.com/truefoundry/trueforge) | 2026-12-25 |
| [kaanozhan/Frame — 仕様駆動とChiefエージェントを備えたADE（エージェント開発環境）](repositories/tools/kaanozhan-frame.md) | [リンク](https://github.com/kaanozhan/Frame) | 2026-12-23 |
| [Graphify-Labs/graphify — コードベースを知識グラフ化するエージェント向けスキル](repositories/tools/graphify-labs-graphify.md) | [リンク](https://github.com/Graphify-Labs/graphify) | 2026-12-20 |
| [SakanaAI/SakanaCode — ハーネス自体をオープンにしたSakana AI公式コーディングエージェント](repositories/tools/sakanaai-sakanacode.md) | [リンク](https://github.com/SakanaAI/SakanaCode) | 2026-12-18 |
| [withastro/flue — Astroチーム製、プログラム可能なTypeScriptエージェントハーネス基盤](repositories/tools/withastro-flue.md) | [リンク](https://github.com/withastro/flue) | 2026-12-15 |
| [karamage/cc-harness-studio — ハーネスを設計・配線・模擬・検証する統合スタジオ](repositories/tools/karamage-cc-harness-studio.md) | [リンク](https://github.com/karamage/cc-harness-studio) | 2026-12-14 |
| [mksglu/context-mode — ツール出力を文脈に入れないコンテキスト節約プラグイン](repositories/tools/mksglu-context-mode.md) | [リンク](https://github.com/mksglu/context-mode) | 2026-12-11 |
| [HKUDS/CLI-Anything — あらゆるソフトウェアをエージェントネイティブにするCLIハーネス生成器](repositories/tools/hkuds-cli-anything.md) | [リンク](https://github.com/HKUDS/CLI-Anything) | 2026-12-11 |
| [anomalyco/opencode — モデル非依存のオープンソース・コーディングエージェント本体](repositories/tools/anomalyco-opencode.md) | [リンク](https://github.com/anomalyco/opencode) | 2026-12-08 |
| [deepseek-ai/deepseek-harness — 「Everything is a Plugin」のDeepSeek公式エージェントハーネス](repositories/tools/deepseek-ai-deepseek-harness.md) | [リンク](https://github.com/deepseek-ai/deepseek-harness) | 2026-12-08 |
| [microsoft/AI-Dev-Gallery — WindowsアプリにローカルAIを組み込む公式サンプル集](repositories/tools/microsoft-ai-dev-gallery.md) | [リンク](https://github.com/microsoft/AI-Dev-Gallery) | 2026-11-25 |
| [getsentry/MobileBuildMCP（旧 XcodeBuildMCP）— iOS/macOS開発をエージェントに開く MCP＋CLI](repositories/tools/getsentry-xcodebuildmcp.md) | [リンク](https://github.com/getsentry/XcodeBuildMCP) | 2026-11-25 |
| [github/gh-aw（GitHub Agentic Workflows）— Markdownで書くエージェント型CI/CD](repositories/tools/github-gh-aw.md) | [リンク](https://github.com/github/gh-aw) | 2026-11-25 |
| [anthropics/claude-code-action — GitHub Actionsで動く公式 Claude Code（レビュー・自動化）](repositories/tools/anthropics-claude-code-action.md) | [リンク](https://github.com/anthropics/claude-code-action) | 2026-11-25 |
| [anthropics/claude-code — ハーネス本体（公式基盤）](repositories/tools/anthropics-claude-code.md) | [リンク](https://github.com/anthropics/claude-code) | 2026-11-25 |
| [openai/codex — ハーネス本体（公式基盤、Codex CLI）](repositories/tools/openai-codex.md) | [リンク](https://github.com/openai/codex) | 2026-11-25 |
| [eyaltoledano/claude-task-master（Task Master AI）— PRDを依存関係付きタスクグラフに変える](repositories/tools/eyaltoledano-claude-task-master.md) | [リンク](https://github.com/eyaltoledano/claude-task-master) | 2026-11-25 |
| [claude-code-starter-kit（cloudnative-co）— ワンコマンドで揃う Claude Code 開発環境](repositories/tools/cloudnative-co-claude-code-starter-kit.md) | [リンク](https://github.com/cloudnative-co/claude-code-starter-kit) | 2026-11-25 |

## 概念・サービス・実践事例（別枠）

### 概念・基礎（62件）

| タイトル | 元情報 | 追加日 |
| --- | --- | --- |
| [ハーネスエンジニアリングとは？AIに開発を任せる仕組みと作り方を図解 — TechTube](non-repo/concepts/techtube-jp-a-harness-engineering.md) | [リンク](https://techtube.jp/a/harness-engineering) | 2027-01-02 |
| [Harness Engineering (Advanced AI Engineering) · Learn & Build AI](non-repo/concepts/learnandbuildai-com-l-advanced-harness-engineering.md) | [リンク](https://learnandbuildai.com/l/advanced/harness-engineering) | 2026-12-28 |
| [仕様駆動開発でAIエージェントを構築する第一歩 ｜ AI Tech Notes](non-repo/concepts/aitechnotes-com-articles-187.md) | [リンク](https://aitechnotes.com/articles/187.html) | 2026-12-27 |
| [ハーネスエンジニアリングの現在地｜記事と OSS 11件を比較 ｜ フナイログ](non-repo/concepts/funailog-com-blog-2026-harness-engineering-landscape.md) | [リンク](https://www.funailog.com/blog/2026/harness-engineering-landscape/) | 2026-12-27 |
| [Claude Code の超能力エンジン：Agent Harness を深く理解する](non-repo/concepts/qiita-com-ohe009528-items-agent-harness.md) | [リンク](https://qiita.com/ohe009528/items/3ffe660636a74d898646) | 2026-12-27 |
| [Harness Engineeringとは？AIエージェントの実行環境を設計する考え方 ｜ Moji](non-repo/concepts/moji-inc-com-articles-harness-engineering-toha-ai-agent.md) | [リンク](https://www.moji-inc.com/articles/harness-engineering-toha-ai-agent-execution-environment) | 2026-12-26 |
| [仕様駆動型AIエンジニアリング（Spec-Driven AI Engineering）：要件定義からテスト、本番運用までAIエージェントと共に信頼性の高いソフトウェアを構築する](non-repo/concepts/note-com-lolo-kiko-n-n92d7f98d13a8.md) | [リンク](https://note.com/lolo_kiko/n/n92d7f98d13a8) | 2026-12-23 |
| [ハーネスエンジニアリングとは何か：プロンプト→コンテキスト→ハーネスへ至るAIエージェント設計の変遷](non-repo/concepts/zenn-dev-yoshihiko555-articles-2984440c37ad9d.md) | [リンク](https://zenn.dev/yoshihiko555/articles/2984440c37ad9d) | 2026-12-23 |
| [Agent Harness Engineering: The Emerging Discipline of Building Runtime Scaffolding Around LLM Agents](non-repo/concepts/github-balakreshnan-samples2026-agent-harness-engineering-report.md) | [リンク](https://github.com/balakreshnan/samples2026/blob/HEAD/ProServIndustry/agent-harness-engineering-report.md) | 2026-12-22 |
| [モデルによって最適なデザインハーネスは変わる（motogram / Zenn）](non-repo/concepts/zenn-dev-motogram-articles-model-harness-fit.md) | [リンク](https://zenn.dev/motogram/articles/model-harness-fit) | 2026-12-21 |
| [ハーネスエンジニアリング入門──「Agent = Model + Harness」で考えるAIエージェント開発の現実解](non-repo/concepts/zenn-dev-aidaruma8-articles-harness-engineering-ai-agent.md) | [リンク](https://zenn.dev/aidaruma8/articles/harness-engineering-ai-agent) | 2026-12-21 |
| [What Is an Agent Harness? Harness Engineering Explained ｜ AcruxCore](non-repo/concepts/acruxcore-com-blog-agent-harness.md) | [リンク](https://acruxcore.com/blog/agent-harness) | 2026-12-20 |
| [【概念】ハーネスエンジニアリングとは？Claude Code・Codexの設定5つ｜バイテックBLOG](non-repo/concepts/bytech-blog-harness-engineering.md) | [リンク](https://bytech.jp/blog/harness-engineering/) | 2026-12-19 |
| [CodexのAGENTS.mdとは？置き場所と書き方のコツ4選・作り方3ステップ｜ロールジャム](non-repo/concepts/roll-jam-blog-codex-agents-md.md) | [リンク](https://roll-jam.co.jp/blog/codex-agents-md/) | 2026-12-19 |
| [Codex harness: AGENTS.md, skills, hooks and sandbox · Planisphere](non-repo/concepts/planisphere-harnesses-codex.md) | [リンク](https://www.planisphere.ooo/harnesses/codex) | 2026-12-19 |
| [AI数学の始め方 ｜ 伊敷喜斗](non-repo/concepts/yoshito-ishiki-math-ai-math-getting-started-html.md) | [リンク](https://yoshito-ishiki-math.github.io/ai-math-getting-started.html) | 2026-12-19 |
| [Harness engineering: everything around the model](non-repo/concepts/runkiri-posts-harness-engineering.md) | [リンク](https://runkiri.com/blog/posts/harness-engineering/) | 2026-12-18 |
| [Claude Codeのハーネスとは？5つのファイルで、毎回同じ手順で作業を任せる方法 ｜ moreo note](non-repo/concepts/moreoweb-claude-code-harness.md) | [リンク](https://moreoweb.com/claude-code-harness/) | 2026-12-17 |
| [Harness Engineering: What an AI Agent Harness Is](non-repo/concepts/www-harness-engineering.md) | [リンク](https://www.systemdesign.academy/harness-engineering) | 2026-12-17 |
| [The Anatomy of an Agent Harness](non-repo/concepts/ai-workflow-library-beta-workflows-the-anatomy-of-an-agent-harness.md) | [リンク](https://ai-workflow-library-beta.vercel.app/en/workflows/the-anatomy-of-an-agent-harness/) | 2026-12-16 |
| [ハーネスエンジニアリングとは？長時間動くAIエージェントを支える設計の型 ｜ bmf-tech](non-repo/concepts/bmf-tech-posts-harness-engineering.md) | [リンク](https://bmf-tech.com/ja/posts/harness-engineering/) | 2026-12-16 |
| [【別枠・概念】Feeling Easier, Working Harder — AI支援は主観的負担を変えずに客観的認知負荷を11.2%上げる（実証研究）](non-repo/concepts/arxiv-abs-2611-12019.md) | [リンク](https://arxiv.org/abs/2611.12019) | 2026-12-15 |
| [What is an agent harness? Parts, examples, and design](non-repo/concepts/theaiengineering-articles-agent-harness.md) | [リンク](https://theaiengineering.com/articles/agent-harness) | 2026-12-15 |
| [AGENTS.md vs. skills: コーディングエージェントを導く方法](non-repo/concepts/circleci-blog-agents-md-vs-skills.md) | [リンク](https://circleci.com/ja/blog/agents-md-vs-skills/) | 2026-12-15 |
| [【2026年】Claude Codeのハーネスエンジニアリングを振り返る](non-repo/concepts/zenn-articles-d4b13cef6f458c.md) | [リンク](https://zenn.dev/aoken/articles/d4b13cef6f458c) | 2026-12-15 |
| [ハーネスエンジニアリングとは？ ― AIを「指示する」から「環境で導く」へ](non-repo/concepts/www-blog-harness-engineering.md) | [リンク](https://www.kcp-8.com/blog/harness-engineering/) | 2026-12-14 |
| [What Harness Engineering Means (OpenAI, Anthropic), Explained · Aliteq](non-repo/concepts/aliteq-harness-engineering-explained.md) | [リンク](https://aliteq.com/harness-engineering-explained) | 2026-12-13 |
| [AGENTS.md・CLAUDE.md・SKILL.md は何が違う？ 毎回読む指示と、使うときだけ読む手順](non-repo/concepts/zenn-articles-00021-agents-claude-skill-md-diff.md) | [リンク](https://zenn.dev/masafumi_ai/articles/00021-agents-claude-skill-md-diff) | 2026-12-12 |
| [【別枠・概念】Unhobbling agent harnesses（Anthropic）— 古いモデルの弱点を補った構造を外す](non-repo/concepts/claude-blog-unhobbling-agent-harnesses.md) | [リンク](https://claude.dev/blog/unhobbling-agent-harnesses) | 2026-12-11 |
| [OpenAI and Anthropic Will Lend You Their Harness. Should You Borrow It?](non-repo/concepts/medium-crhisto-openai-and-anthropic-will-lend-you-their-harness-should-you-borro.md) | [リンク](https://medium.com/@crhisto/openai-and-anthropic-will-lend-you-their-harness-should-you-borrow-it-31d9ea42cd2e) | 2026-12-07 |
| [1M Lines. Zero Typed by Humans. The Harness Engineering Did the Work.](non-repo/concepts/researchaudio-p-new-post-288f.md) | [リンク](https://researchaudio.io/p/new-post-288f) | 2026-12-06 |
| [Claude Codeとは何か — 概念・誕生の背景・全体像 ｜ Claude Code完全解説書 第1章 ｜ 株式会社homula](non-repo/concepts/www-claude-code-what-is-claude-code.md) | [リンク](https://www.homula.jp/learn/guides/claude-code/what-is-claude-code) | 2026-12-06 |
| [【別枠・概念】LF Research調査「生成AI時代のOSS開発」— PRの約25%が AI Slop、レビュー負担が大規模プロジェクトに集中](non-repo/concepts/www-blog-navigating-open-source-software-development-in-the-generative-ai-era-ba.md) | [リンク](https://www.linuxfoundation.org/blog/navigating-open-source-software-development-in-the-generative-ai-era-balancing-velocity-and-community-health) | 2026-12-05 |
| [「それもハーネスですか？」AIエージェント時代のHarness Engineeringを整理する](non-repo/concepts/zenn-articles-1f2b14df8975ea.md) | [リンク](https://zenn.dev/sho7650/articles/1f2b14df8975ea) | 2026-12-05 |
| [AIコーディングエージェントのための Harness Engineering とは？](non-repo/concepts/zenn-articles-c74fcdb62a77ab.md) | [リンク](https://zenn.dev/yuuaan/articles/c74fcdb62a77ab) | 2026-12-04 |
| [What is Agent Harness?](non-repo/concepts/zenn-articles-agent-harness-102.md) | [リンク](https://zenn.dev/shu279/articles/agent-harness?locale=en) | 2026-12-04 |
| [【別枠・概念】Claude Codeで理解する「ハーネス」入門から設計・実践まで（Zenn / shirochan）](non-repo/concepts/zenn-articles-7b6f7bb878fe68.md) | [リンク](https://zenn.dev/shirochan/articles/7b6f7bb878fe68) | 2026-12-03 |
| [Agent Harness Engineering](non-repo/concepts/www-articles-agent-harness-engineering.md) | [リンク](https://www.howard86.com/articles/agent-harness-engineering/) | 2026-12-03 |
| [Claude Code のハーネスとは何か](non-repo/concepts/zenn-articles-571bd944d0cb0d-97.md) | [リンク](https://zenn.dev/salt2/articles/571bd944d0cb0d) | 2026-12-03 |
| [Harness Engineering: Beyond Prompt and Context Engineering](non-repo/concepts/blog-harness-engineering.md) | [リンク](https://blog.niradler.com/harness-engineering) | 2026-12-03 |
| [AI Harness Engineering入門：エージェントを包む実行層を契約として設計する](non-repo/concepts/zenn-articles-ai-harness-engineering-20260515.md) | [リンク](https://zenn.dev/suwash/articles/ai-harness-engineering_20260515) | 2026-12-02 |
| [Agent Harnessとは？](non-repo/concepts/zenn-articles-agent-harness.md) | [リンク](https://zenn.dev/shu279/articles/agent-harness) | 2026-12-02 |
| [【別枠・実践事例】Claude Codeで11スキル作ったら、全部ハーネスの構成要素だった（Zenn / ryuka_lucas）](non-repo/concepts/zenn-articles-agent-teams-harness-engineering.md) | [リンク](https://zenn.dev/ryuka_lucas/articles/agent-teams-harness-engineering) | 2026-12-01 |
| [Harness Engineering: Anatomy, Architecture, and Evolution of Coding Agents — A Source-Code Study of Eleven Systems](non-repo/concepts/arxiv-pdf-2609-00006-pdf.md) | [リンク](https://arxiv.org/pdf/2609.00006.pdf) | 2026-12-01 |
| [Agent Harness Engineering: Principles, Codex, and Research Survey](non-repo/concepts/www-guides-agent-harness-engineering.md) | [リンク](https://www.getorchestra.io/guides/agent-harness-engineering) | 2026-12-01 |
| [The Harness Is Everything You Can Swap Without Retraining the Model](non-repo/concepts/bogdanbaciu-thoughts-the-harness-is-everything-you-can-swap.md) | [リンク](https://bogdanbaciu.com/thoughts/the-harness-is-everything-you-can-swap) | 2026-11-30 |
| [AI Harness Engineering: A Runtime Substrate for Foundation-Model Software Agents](non-repo/concepts/arxiv-pdf-2605-13357.md) | [リンク](https://arxiv.org/pdf/2605.13357) | 2026-11-30 |
| [ハーネスエンジニアリングとは？AIエージェントを安全に動かす設計｜BizCodeX-FDE](non-repo/concepts/fde-knowledge-harness-engineering.md) | [リンク](https://fde.bizcodex.jp/knowledge/harness-engineering/) | 2026-11-29 |
| [AI Harness Engineering: A Runtime Substrate for Foundation-Model Software Agents](non-repo/concepts/export-pdf-2605-13357.md) | [リンク](https://export.arxiv.org/pdf/2605.13357) | 2026-11-29 |
| [Harness Engineering: From AI-Assisted to AI-Driven, What Is Software Engineering Undergoing?](non-repo/concepts/dev-oug-harness-engineering-from-ai-assisted-to-ai-driven-what-is-software-engin.md) | [リンク](https://dev.to/oug/harness-engineering-from-ai-assisted-to-ai-driven-what-is-software-engineering-undergoing-l6n) | 2026-11-28 |
| [The Anatomy of an Agent Harness](non-repo/concepts/dev-aniruddhaadak-the-anatomy-of-an-agent-harness-1n1j.md) | [リンク](https://dev.to/aniruddhaadak/the-anatomy-of-an-agent-harness-1n1j) | 2026-11-28 |
| [普通の企業で「コーディングエージェント」を定着させるための3ステップ　OpenAI Japan瀬良氏が説明](non-repo/concepts/atmarkit-22-news019-html.md) | [リンク](https://atmarkit.itmedia.co.jp/ait/articles/2604/22/news019.html) | 2026-11-27 |
| [Harness Engineering Is the Operating System for AI Software Delivery](non-repo/concepts/hackernoon-harness-engineering-is-the-operating-system-for-ai-software-delivery.md) | [リンク](https://hackernoon.com/harness-engineering-is-the-operating-system-for-ai-software-delivery?ref=hackernoon.com) | 2026-11-27 |
| [Claude Code のハーネスとは何か](non-repo/concepts/zenn-articles-571bd944d0cb0d.md) | [リンク](https://zenn.dev/salt2/articles/571bd944d0cb0d?redirected=1) | 2026-11-26 |
| [ハーネスエンジニアリングとは？ループとの違いや6要素・導入手順を解説 ｜ テックゴー](non-repo/concepts/tech-go-ai-harness-engineering.md) | [リンク](https://tech-go.jp/it-engineer/skill/ai/harness-engineering) | 2026-11-26 |
| [AI Harness Engineering: A Runtime Substrate for Foundation-Model Software Agents](non-repo/concepts/arxiv-pdf-2605-13357v1.md) | [リンク](https://arxiv.org/pdf/2605.13357v1) | 2026-11-26 |
| [AIエージェントと開発サイクル: 認知負荷は消えず、判断と監督へ再配分される（Amplify）](non-repo/concepts/www-blog-ai-agents-dev-cycle-cognitive-load.md) | [リンク](https://www.amplifyit.io/blog/ai-agents-dev-cycle-cognitive-load) | 2026-11-25 |
| [AI Slop 問題の深刻化と対策 — 検証・理解・責任を生成速度に追いつかせる](non-repo/concepts/zenn-articles-1f1f79261fdc04.md) | [リンク](https://zenn.dev/proyuki02/articles/1f1f79261fdc04) | 2026-11-25 |
| [【別枠・概念】認知負荷理論とTeam Topologiesで考えるAI時代のソフトウェア開発（Qiita）](non-repo/concepts/qiita-items-f04f47e9a35cd14ad288.md) | [リンク](https://qiita.com/Yasushi-Mo/items/f04f47e9a35cd14ad288) | 2026-11-25 |
| [【別枠・概念】エージェントのためのコンテキストエンジニアリング（Anthropic）](non-repo/concepts/www-engineering-effective-context-engineering-for-ai-agents.md) | [リンク](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | 2026-11-25 |
| [【別枠・概念】Harness engineering（OpenAI）— 人間がコードを書かない開発で学んだこと](non-repo/concepts/openai-index-harness-engineering.md) | [リンク](https://openai.com/index/harness-engineering/) | 2026-11-25 |
| [【別枠・概念】長時間実行エージェントのためのハーネス設計（Anthropic）](non-repo/concepts/www-engineering-effective-harnesses-for-long-running-agents.md) | [リンク](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) | 2026-11-25 |

### 実践・構築（30件）

| タイトル | 元情報 | 追加日 |
| --- | --- | --- |
| [仕様駆動開発でAIエージェントを構築する第一歩 ｜ AI Tech Notes](non-repo/practice/www-aitechnotes-com-articles-187.md) | [リンク](https://www.aitechnotes.com/articles/187.html) | 2026-12-28 |
| [【実践事例・公開リポジトリなし】2026年末AIコーディング・ハーネス設計の現在地——ROUTE06・MIXI・ホワイトヘルスケア3社の実践解剖（PiRouterブログ）](non-repo/practice/pirouter-ai-ja-blog-ai-coding-harness-2026-year-end-architecture-ja.md) | [リンク](https://pirouter.ai/ja/blog/ai-coding-harness-2026-year-end-architecture-ja) | 2026-12-27 |
| [Build your own AI code review agent in CI](non-repo/practice/dev-to-lvndry-build-your-own-ai-code-review-agent-in-ci.md) | [リンク](https://dev.to/lvndry/build-your-own-ai-code-review-agent-in-ci-4mai) | 2026-12-25 |
| [【実践事例・公開リポジトリなし】Claudeのハーネスの作り方 — 止まる条件を先に決める自作ハーネス（Umezawa LLC）](non-repo/practice/umezawa-pro-articles-claude-code-autopilot-harness.md) | [リンク](https://umezawa.pro/articles/claude-code-autopilot-harness/) | 2026-12-24 |
| [仕様駆動開発でAIエージェントを構築する——実践的な始め方 ｜ AI Tech Notes](non-repo/practice/aitechnotes-com-spec-driven-development-ai-agent.md) | [リンク](https://www.aitechnotes.com/spec-driven-development-ai-agent.html) | 2026-12-24 |
| [AI駆動開発ハーネス「Crucible」の実用事例 ― ゲーム開発726タスクの実測](non-repo/practice/qiita-com-yoshimitsu-k-i-a-items-609f3eb0cf3d7490f8ee.md) | [リンク](https://qiita.com/yoshimitsu-k-i-a/items/609f3eb0cf3d7490f8ee) | 2026-12-21 |
| [【別枠・概念】AI駆動開発の効果はワークフローで決まる — CI/CDを「実行できる言語化」として育てる（Qiita / NTTドコモソリューションズ）](non-repo/practice/qiita-items-a51abbb477978cd1eada.md) | [リンク](https://qiita.com/dsol_524kota/items/a51abbb477978cd1eada) | 2026-12-14 |
| [How to Use Codex CLI ｜ AGENTS.md & config.toml Setup ｜ daglo](non-repo/practice/daglo-blog-codex-cli-setup-agents-md-guide-daglo.md) | [リンク](https://daglo.ai/d/en/blog/codex-cli-setup-agents-md-guide-daglo) | 2026-12-14 |
| [Beyond the Prompt: Codex CLI Mastery](non-repo/practice/codex-29-codex-cli-mastery-beyond-the-prompt.md) | [リンク](https://codex.danielvaughan.com/2026/05/29/codex-cli-mastery-beyond-the-prompt/) | 2026-12-14 |
| [【別枠・実践事例】Claude Codeを司令塔にしてCodexを裏で動かす：一人開発のハーネスの組み方（Zenn / qzailabs）](non-repo/practice/zenn-articles-claude-code-codex-harness-map-rules-hooks.md) | [リンク](https://zenn.dev/qzailabs/articles/claude-code-codex-harness-map-rules-hooks) | 2026-12-13 |
| [Harness Engineering Guide: How to Build an AI Agent Harness](non-repo/practice/www-news-harness-engineering-complete-guide-ai-agent-codex-2026.md) | [リンク](https://www.nxcode.io/resources/news/harness-engineering-complete-guide-ai-agent-codex-2026) | 2026-12-13 |
| [【別枠・実践】これ1本でわかる：AIが動くハーネスの整え方と育て方（Qiita / miruky）](non-repo/practice/qiita-items-0e16e9ddc811e13d6b04.md) | [リンク](https://qiita.com/miruky/items/0e16e9ddc811e13d6b04) | 2026-12-12 |
| [AIエージェント時代のハーネスエンジニアリング Claude Code実装編](non-repo/practice/speakerdeck-tame-aiezientoshi-dai-nohanesuenziniaringu-claude-codeshi-zhuang-bia.md) | [リンク](https://speakerdeck.com/tame/aiezientoshi-dai-nohanesuenziniaringu-claude-codeshi-zhuang-bian) | 2026-12-12 |
| [【実践事例・公開リポジトリなし】ハーネスは薄くすべき？52本のSkillと800コミット分のハーネスを見直して気づいた「残すべきもの」（FLINTERS）](non-repo/practice/zenn-articles-9a48d9514ba162.md) | [リンク](https://zenn.dev/flinters_blog/articles/9a48d9514ba162) | 2026-12-11 |
| [【実践事例・公開リポジトリなし】ハーネスの「割れ窓」を2週間直し続けた記録（mediba）— 帰属の言い換えと文→手順→hookの階層](non-repo/practice/zenn-articles-fc023ae76668b1.md) | [リンク](https://zenn.dev/mediba/articles/fc023ae76668b1) | 2026-12-10 |
| [【実践事例・公開リポジトリなし】失敗から実装をした実装ハーネス（ディップ）— 3回の作り直しと数字による見直し](non-repo/practice/zenn-articles-6cf95cad1ce8c5.md) | [リンク](https://zenn.dev/dip_techblog/articles/6cf95cad1ce8c5) | 2026-12-10 |
| [【実践事例・公開リポジトリなし】チームへのハーネス導入 — 置き方3方式を実測比較しHome Repo方式を選んだ記録（Qiita / 0ta2、スタンバイ）](non-repo/practice/qiita-items-c8c63e43ec752d31cdd3.md) | [リンク](https://qiita.com/0ta2/items/c8c63e43ec752d31cdd3) | 2026-12-09 |
| [「Gemini」「Claude Code」「Codex」　全社展開・本番実装に役立つ5つのポイント](non-repo/practice/atmarkit-24-news007-html.md) | [リンク](https://atmarkit.itmedia.co.jp/ait/spv/2605/24/news007.html) | 2026-12-09 |
| [How to Build an AI-Powered Code Review Bot with GitHub Action, Slack, and LLMs](non-repo/practice/dev-cuongnp-how-to-build-an-ai-powered-code-review-bot-with-github-action-slack.md) | [リンク](https://dev.to/cuongnp/how-to-build-an-ai-powered-code-review-bot-with-github-action-slack-and-llms-3iik) | 2026-12-08 |
| [【実践事例・公開リポジトリなし】Claude CodeとCodex、本番実装を書かせるならどちらか — ブラインド比較でハーネスの振り分けを直した記録（Zenn / qzailabs）](non-repo/practice/zenn-articles-claude-code-codex-same-task-blind-review.md) | [リンク](https://zenn.dev/qzailabs/articles/claude-code-codex-same-task-blind-review) | 2026-12-07 |
| [I shipped my first agentic workflow on GitHub Actions — 4 AI reviewers on every PR](non-repo/practice/dev-pponali-i-shipped-my-first-agentic-workflow-on-github-actions-4-ai-reviewers.md) | [リンク](https://dev.to/pponali/i-shipped-my-first-agentic-workflow-on-github-actions-4-ai-reviewers-on-every-pr-321b) | 2026-12-07 |
| [【別枠・実践】Claude Codeのハーネスエンジニアリング — 7つの置き場の組み方とSaixの実例（AIエージェント研究所）](non-repo/practice/saix-harness-engineering-claude.md) | [リンク](https://saix.co.jp/harness-engineering-claude/) | 2026-12-06 |
| [Add an AI Code Reviewer to Your Workflows with GitHub Actions](non-repo/practice/sebastien-p-ai-code-review-agent-github-actions.md) | [リンク](https://sebastien.tech/p/ai-code-review-agent-github-actions/) | 2026-12-06 |
| [【別枠・実践】ハーネスエンジニアリングのやり方 — 失敗した場所から1つずつ固め、モデルが替われば引く（yoshihiko.tech）](non-repo/practice/www-blog-harness-engineering-how-to.md) | [リンク](https://www.yoshihiko.tech/blog/harness-engineering-how-to) | 2026-12-02 |
| [Harness Engineering for AI-Agent Software Delivery: What to Build and When (October 2026) - Claude](non-repo/practice/claude-artifacts-a4fc1a9f-814f-4d40-b76f-9b153626139c.md) | [リンク](https://claude.ai/public/artifacts/a4fc1a9f-814f-4d40-b76f-9b153626139c) | 2026-12-02 |
| [【実践事例・公開リポジトリなし】Claude Codeにレガシー移植を任せるためのハーネス設計 ― 文章のルールを機械のレールに変える（ムクイル）](non-repo/practice/zenn-articles-284335e6103b22.md) | [リンク](https://zenn.dev/mukuil_blog/articles/284335e6103b22) | 2026-11-29 |
| [Harness Engineering Best Practices from Anthropic and OpenAI](non-repo/practice/gist-celesteanders-21edad2367c8ede2ff092bd87e56a26f.md) | [リンク](https://gist.github.com/celesteanders/21edad2367c8ede2ff092bd87e56a26f) | 2026-11-29 |
| [Claude Code Hooks完全ガイド — 18イベントと4種のフックタイプの活用法（Qiita）](non-repo/practice/qiita-items-2250545254288e6cca6d.md) | [リンク](https://qiita.com/kai_kou/items/2250545254288e6cca6d) | 2026-11-25 |
| [【別枠・実践事例】スクラムからAI-DLCへ — AI駆動で開発プロセス自体を作り替えた実践（Zenn）](non-repo/practice/zenn-articles-1481cd7cbb87f7.md) | [リンク](https://zenn.dev/yydevelop/articles/1481cd7cbb87f7) | 2026-11-25 |
| [【実践事例・公開リポジトリなし】自分の代わりに動くAgentへ。Claude CodeとCodexで作る自律改善ハーネス](non-repo/practice/zenn-articles-9562962cc181a1.md) | [リンク](https://zenn.dev/nttdata_tech/articles/9562962cc181a1) | 2026-11-25 |

### スキル・プレイブック（22件）

| タイトル | 元情報 | 追加日 |
| --- | --- | --- |
| [ai-mission-manager/agents/pstack/README.md at ef5d3be81777192f01400cbd8dcd7170b3f76813 · pierophp/ai-mission-manager](non-repo/skills/pierophp-ai-mission-manager-agents-pstack-readme.md) | [リンク](https://github.com/pierophp/ai-mission-manager/blob/HEAD/agents/pstack/README.md) | 2026-12-26 |
| [plugins/pstack at 02c03a9deddad3aef581da053cecf9603b8caba1 - erickim/plugins - Forgejo](non-repo/skills/git-tla-so-erickim-plugins-pstack-02c03a9.md) | [リンク](https://git.tla.so/erickim/plugins/src/commit/02c03a9deddad3aef581da053cecf9603b8caba1/pstack) | 2026-12-25 |
| [On pstack: inside Lauren Tan’s agentic engineering package](non-repo/skills/thetokendepartment-com-guides-on-pstack.md) | [リンク](https://thetokendepartment.com/guides/on-pstack/) | 2026-12-24 |
| [pstack](non-repo/skills/git-tla-so-erickim-plugins-pstack-readme.md) | [リンク](https://git.tla.so/erickim/plugins/raw/commit/881e794248cd8d3855807abd7e48f2083809d175/pstack/README.md) | 2026-12-24 |
| [pstack/pstack at main · yxhta/pstack](non-repo/skills/github-blesdmm-kdns-fr-yxhta-pstack-tree-main-pstack.md) | [リンク](https://github.blesdmm.kdns.fr/yxhta/pstack/tree/main/pstack) | 2026-12-22 |
| [Can SKILL.md Give Your Coding Agent a Senior Engineer’s Mindset? I Put pstack to the Test](non-repo/skills/builder-aws-can-skillmd-give-your-coding-agent-a-senior-engineers-mindset.md) | [リンク](https://builder.aws.com/content/3Nmb7j3CnTBfxMuyyrewuQFlO68/can-skillmd-give-your-coding-agent-a-senior-engineers-mindset-i-put-pstack-to-the-test) | 2026-12-22 |
| [awesome-projects/poteto-mode - vilor](non-repo/skills/code-vilor-com-awesome-projects-poteto-mode-src-branch-pstack-bump-0-11-1.md) | [リンク](https://code.vilor.com/awesome-projects/poteto-mode/src/branch/pstack/bump-0-11-1) | 2026-12-21 |
| [harness ｜ Skills Marketplace · LobeHub](non-repo/skills/lobehub-com-skills-openclaw-skills-harness.md) | [リンク](https://lobehub.com/skills/openclaw-skills-harness) | 2026-12-20 |
| [agents-md — free skill — Foxera Group](non-repo/skills/www-foxeragroup-uk-skills-codex-only-skills-agents-md.md) | [リンク](https://www.foxeragroup.uk/skills/codex-only-skills/agents-md/) | 2026-12-20 |
| [plugins/pstack/README.md at f721e2e75332b198f66655db96d7c6446fc36a0e](non-repo/skills/git-pstack-readme-md-197.md) | [リンク](https://git.tla.so/erickim/plugins/src/commit/f721e2e75332b198f66655db96d7c6446fc36a0e/pstack/README.md) | 2026-12-18 |
| [harness ｜ Skills Marketplace · LobeHub](non-repo/skills/lobehub-skills-openclaw-skills-harness.md) | [リンク](https://lobehub.com/nl/skills/openclaw-skills-harness) | 2026-12-18 |
| [Readme](non-repo/skills/git-pstack-readme-md-187.md) | [リンク](https://git.tla.so/erickim/plugins/raw/commit/b64f02a456924867d0d293cdb2f94eaecd25b50a/pstack/README.md) | 2026-12-17 |
| [Readme of lucanerlich/pstack](non-repo/skills/agent-plugins-pstack-readme.md) | [リンク](https://agent-plugins.directory/lucanerlich/pstack/readme) | 2026-12-16 |
| [AGENTS.md Skill for Codex: Write Lean Project Rules](non-repo/skills/codexskills-codex-agents-md-authoring.md) | [リンク](https://codexskills.dev/skills/codex/agents-md-authoring/) | 2026-12-13 |
| [harness-engineering — Skill for Codex by fiveonecode/agent-skills](non-repo/skills/agentmods-agent-skills-harness-engineering.md) | [リンク](https://agentmods.dev/skills/fiveonecode/agent-skills/harness-engineering) | 2026-12-12 |
| [plugins/pstack at 90ac966ade58d248ae895683debe25233638b3e8 - erickim/plugins - Forgejo](non-repo/skills/git-90ac966ade58d248ae895683debe25233638b3e8-pstack.md) | [リンク](https://git.tla.so/erickim/plugins/src/commit/90ac966ade58d248ae895683debe25233638b3e8/pstack) | 2026-12-10 |
| [pstack (multi-harness port)](non-repo/skills/followagents-agents-pstack-claude.md) | [リンク](https://followagents.com/en/agents/pstack-claude) | 2026-12-10 |
| [yuxiaowang-520/harness-craft · Developer tools Agent Skill ｜ MCPMarkets](non-repo/skills/mcpmarkets-skills-yuxiaowang-520-harness-craft.md) | [リンク](https://mcpmarkets.com/en/skills/yuxiaowang-520-harness-craft) | 2026-12-10 |
| [plugins/pstack/README.md at d4d1e656b0668d67ea5d42efcd8e61e042f24079](non-repo/skills/git-pstack-readme-md.md) | [リンク](https://git.tla.so/erickim/plugins/src/commit/d4d1e656b0668d67ea5d42efcd8e61e042f24079/pstack/README.md) | 2026-12-09 |
| [Codex agent skill](non-repo/skills/marketplace-items-jacob-balslev-skill-graph-marketplace-skills-codex.md) | [リンク](https://marketplace.agentscli.com/items/jacob-balslev-skill-graph-marketplace-skills-codex) | 2026-12-08 |
| [pstack · Build Daily](non-repo/skills/builddaily-resources-pstack.md) | [リンク](https://builddaily.io/resources/pstack/) | 2026-12-01 |
| [Codexで使っているAGENTS.mdと6つのスキル](non-repo/skills/zenn-articles-codex-agents-and-skills.md) | [リンク](https://zenn.dev/tamitami/articles/codex-agents-and-skills) | 2026-11-27 |

### 検証・ガードレール（25件）

| タイトル | 元情報 | 追加日 |
| --- | --- | --- |
| [How to Guardrail an AI Agent's CI/CD Pipeline](non-repo/guardrails/tlmforge-dev-blog-guardrail-ai-agent-cicd-pipeline.md) | [リンク](https://tlmforge.dev/blog/guardrail-ai-agent-cicd-pipeline/) | 2027-01-02 |
| [Autonomous AI Code Reviewer in GitHub Pull Requests](non-repo/guardrails/fullstackailab-com-en-ai-engineering-agents-cicd-ai-code-reviewer-github-actions.md) | [リンク](https://www.fullstackailab.com/en/ai-engineering/agents-cicd/ai-code-reviewer-github-actions) | 2027-01-02 |
| [Automated AI Code Review Agents in GitHub Actions CI: 2027 Implementation Guide](non-repo/guardrails/developersdigest-tech-blog-automated-ai-code-review-agents-in-github-actions-ci-2027.md) | [リンク](https://www.developersdigest.tech/blog/automated-ai-code-review-agents-in-github-actions-ci-2027) | 2027-01-01 |
| [【別枠・概念】Claude Codeのハーネス設計に共通する8つのプラクティス（tackman / Zenn）](non-repo/guardrails/zenn-dev-tackman-articles-2f58184ce66a98.md) | [リンク](https://zenn.dev/tackman/articles/2f58184ce66a98) | 2026-12-29 |
| [家のマシンを寄せ集めてローカルLLM自律開発withGitLabのPoCやってみた](non-repo/guardrails/zenn-dev-nttdata-tech-articles-e038fb6bd28404.md) | [リンク](https://zenn.dev/nttdata_tech/articles/e038fb6bd28404) | 2026-12-29 |
| [How to Automate Code Reviews with AI GitHub Actions](non-repo/guardrails/dev-to-alex-avatrixstudio-how-to-automate-code-reviews.md) | [リンク](https://dev.to/alex_avatrixstudio/how-to-automate-code-reviews-with-ai-github-actions-5dc3) | 2026-12-29 |
| [OpenAI Assistants GitHub Actions code review: Production Guide](non-repo/guardrails/aidecodes-in-guides-openai-assistants-github-actions-code-review.md) | [リンク](https://aidecodes.in/guides/openai-assistants-github-actions-code-review/) | 2026-12-26 |
| [【概念】AIが書くコードを「スロップ」にしない — 決定論的な制約と検証をコードベースに組み込む（hdknr blog）](non-repo/guardrails/hdknr-github-io-blogs-posts-2026-12-agent-code-slop-deterministic-checks.md) | [リンク](https://hdknr.github.io/blogs/posts/2026/12/agent-code-slop-deterministic-checks/) | 2026-12-24 |
| [【別枠・実践事例】Agent workflows in CI: safe automation, fork security, and cost guards（Flavio Copes）](non-repo/guardrails/flaviocopes-agent-workflows-in-ci.md) | [リンク](https://flaviocopes.com/agent-workflows-in-ci/) | 2026-12-17 |
| [【別枠・概念】「すべてのコードはゴミである」から月1.1万PRへ — AI Slopを決定論的制約で防ぐ信頼性構築論（Zenn / dragon1208）](non-repo/guardrails/zenn-articles-ca4126bf9083c7.md) | [リンク](https://zenn.dev/dragon1208/articles/ca4126bf9083c7) | 2026-12-13 |
| [AIエージントにテストファーストで開発を任せるためのAPIテスト基盤｜柴田 芳樹](non-repo/guardrails/note-n-n6b050f404c19.md) | [リンク](https://note.com/yoshiki_shibata/n/n6b050f404c19) | 2026-12-09 |
| [【概念・研究】Evaluating Code Slop in Long-Horizon Coding Agents — コードSlopを測り、実行中の監視型クリーンアップが最も効くと示した論文（arXiv:2612.01914）](non-repo/guardrails/arxiv-abs-2612-01914.md) | [リンク](https://arxiv.org/abs/2612.01914) | 2026-12-08 |
| [How I Built a Multi-Agent Code Review Pipeline](non-repo/guardrails/dev-thegdsks-how-i-built-a-multi-agent-code-review-pipeline-47i.md) | [リンク](https://dev.to/thegdsks/how-i-built-a-multi-agent-code-review-pipeline-47i) | 2026-12-08 |
| [エージェントがコードを書く時代に、TDDはまだ意味があるのか？](non-repo/guardrails/blog-ja-tdd.md) | [リンク](https://blog.openreplay.com/ja/tdd-エージェントがコードを書く/) | 2026-12-07 |
| [【実践事例・公開リポジトリなし】本番DBしかない個人アプリで、Claude Codeに時刻表データ更新を任せてみた（Zenn / h1us3h）](non-repo/guardrails/zenn-articles-85b292cb275c4f.md) | [リンク](https://zenn.dev/h1us3h/articles/85b292cb275c4f) | 2026-12-05 |
| [契約に基づくAIエージェントの接地：仕様駆動型テスト生成の実証評価（日本語訳） ｜ AIDB](non-repo/guardrails/ai-data-base-paper-ja-2608-17177.md) | [リンク](https://ai-data-base.com/paper-ja/2608.17177) | 2026-12-05 |
| [【実践事例・公開リポジトリなし】kubell（Chatwork）: ハーネスの効果を測り、上積みがなければやめる運用](non-repo/guardrails/zenn-articles-ec90d47598bf1d.md) | [リンク](https://zenn.dev/kubell/articles/ec90d47598bf1d) | 2026-12-04 |
| [Test-Driven AI Agent Definition (TDAD): Compiling Tool-Using Agents from Behavioral Specifications](non-repo/guardrails/arxiv-html-2603-08806v1.md) | [リンク](https://arxiv.org/html/2603.08806v1) | 2026-12-04 |
| [【別枠・概念】AI Slop as a Process Problem — 品質基準をパイプラインゲートとして符号化する（AgentPatterns.ai）](non-repo/guardrails/www-workflows-slop-as-process-problem.md) | [リンク](https://www.agentpatterns.ai/workflows/slop-as-process-problem/) | 2026-12-03 |
| [Harness Engineering for AI Code Review -- How OpenAI, Anthropic, and HumanLayer Control Agent-to-Agent Review](non-repo/guardrails/dev-kenimo49-harness-engineering-for-ai-code-review-how-openai-anthropic-and-hum.md) | [リンク](https://dev.to/kenimo49/harness-engineering-for-ai-code-review-how-openai-anthropic-and-humanlayer-control-3f5h) | 2026-11-28 |
| [Claude Code 公式ガイド「Automate actions with hooks」— 決定論的ガードレールの原典](non-repo/guardrails/code-en-hooks-guide.md) | [リンク](https://code.claude.com/docs/en/hooks-guide) | 2026-11-25 |
| [【別枠・実践】Claude Code hooksでAIエージェントの暴走を“仕組み”で止める5レシピ（Qiita）](non-repo/guardrails/qiita-items-b3a5f0aff88c353b75ef.md) | [リンク](https://qiita.com/akira_papa_AI/items/b3a5f0aff88c353b75ef) | 2026-11-25 |
| [AI生成コードはコードレビュー負担を増やす — 「senior engineer tax」の実測（Faros）](non-repo/guardrails/www-blog-ai-code-quality-senior-engineer-review-burden.md) | [リンク](https://www.faros.ai/blog/ai-code-quality-senior-engineer-review-burden) | 2026-11-25 |
| [【別枠・概念】GitClear調査「Coding on Copilot」— AI普及でコード品質に下向き圧力（AI Slopの実証データ）](non-repo/guardrails/www-coding-on-copilot-data-shows-ais-downward-pressure-on-code-quality.md) | [リンク](https://www.gitclear.com/coding_on_copilot_data_shows_ais_downward_pressure_on_code_quality) | 2026-11-25 |
| [【別枠・実践】AI生成コードのレビュー設計 — 何を人間が見るべきか（FIXIT）](non-repo/guardrails/fixit-insights-ai-code-review-design.md) | [リンク](https://fixit.co.jp/insights/ai-code-review-design/) | 2026-11-25 |

### ループ・自律実行（11件）

| タイトル | 元情報 | 追加日 |
| --- | --- | --- |
| [Build Self-Improving AI Agents with Loop Engineering](non-repo/loops/youmind-landing-build-self-improving-ai-agents.md) | [リンク](https://youmind.com/landing/x-viral-articles/build-self-improving-ai-agents) | 2026-12-30 |
| [Four Loops for Self-Improving AI Agents](non-repo/loops/buildaitaste-deep-dives-four-loops-for-self-improving-ai-agents.md) | [リンク](https://buildaitaste.com/deep-dives/four-loops-for-self-improving-ai-agents) | 2026-12-30 |
| [Loop Engineering：讓 Agent 持續自我改善的四層迴圈設計](non-repo/loops/hackmd-io-slking995-ry00vhgbmx.md) | [リンク](https://hackmd.io/@slking995/ry00vHgBMx) | 2026-12-29 |
| [Loop Engineering and Self-Improving Code: A Research Report](non-repo/loops/github-com-eobodoechine-loop-engineering-research.md) | [リンク](https://github.com/eobodoechine/loop-engineering/blob/HEAD/research/loop-engineering-self-improving-code.md) | 2026-12-28 |
| [Loop Engineering，给 AI Agent 设计可验证的自我迭代循环](non-repo/loops/misaka-9982-com-2026-06-17-loop-engineering.md) | [リンク](https://www.misaka-9982.com/2026/06/17/loop-engineering/) | 2026-12-25 |
| [ループエンジニアリング入門:自分をループの外に出す](non-repo/loops/zenn-dev-aiandao-articles-loop-engineering-20260629.md) | [リンク](https://zenn.dev/aiandao/articles/loop-engineering-20260629) | 2026-12-23 |
| [【実践事例・公開リポジトリなし】開発ハーネスに「ループエンジニアリング」を実装してAIコーディングの不具合を0件にした（Qiita / hisaju）](non-repo/loops/qiita-items-074d22fee2635d28eb46.md) | [リンク](https://qiita.com/hisaju/items/074d22fee2635d28eb46) | 2026-12-08 |
| [AIに「停止条件ファイル」を1枚渡したら、ゲームを39周“自走改善”した話【実録#27・ループ設計】｜楽したいAI自動化エンジニア](non-repo/loops/note-n-nab51bfc3a22a.md) | [リンク](https://note.com/lazy_engineer/n/nab51bfc3a22a) | 2026-12-05 |
| [【別枠・実践事例】判断軸を育てるループエンジニアリング — Codexとの開発で、経験を次の判断につなぐ（Zenn / sboai_tech）](non-repo/loops/zenn-articles-9f2017d8920599.md) | [リンク](https://zenn.dev/sboai_tech/articles/9f2017d8920599) | 2026-12-02 |
| [【別枠・概念】長時間実行アプリのためのハーネス設計 — 生成と評価を分ける（Anthropic）](non-repo/loops/www-engineering-harness-design-long-running-apps.md) | [リンク](https://www.anthropic.com/engineering/harness-design-long-running-apps) | 2026-11-26 |
| [Claude Code Hooks×Routines×Workflow — 自動化3層で組む開発自動化パイプライン（Zenn）](non-repo/loops/zenn-articles-3a4fdda1d5c743.md) | [リンク](https://zenn.dev/0h_n0/articles/3a4fdda1d5c743) | 2026-11-25 |

### ツール・製品（2件）

| タイトル | 元情報 | 追加日 |
| --- | --- | --- |
| [@mccune1224/pi-pstack · Packages · Pi](non-repo/tools/pi-mccune1224-pi-pstack.md) | [リンク](https://pi.dev/packages/@mccune1224/pi-pstack?name=PI%3D&page=102) | 2026-11-30 |
| [【別枠・サービス利用】Visual Studio × GitHub Copilot — レガシーWindowsデスクトップ（C++/MFC、C#/WinForms・WPF）へのAI適用](non-repo/tools/learn-ide-copilot-agent-mode.md) | [リンク](https://learn.microsoft.com/en-us/visualstudio/ide/copilot-agent-mode?view=vs-2022) | 2026-11-25 |
