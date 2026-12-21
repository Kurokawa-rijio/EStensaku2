# EStensaku2（ES添削）

ESの下書きと添削を Claude Code で行うための、小さな作業場。
EStensaku の洗練版で、決まりはそれぞれ1か所にだけ書く。

## 使い方

1. `templates/es_facts.md` をもとに、自分の事実の正本を `people/<ID>/es_facts.md` に作る。
2. `/ES作成 <人のID> <企業名> <イベント名>` を実行し、設問と字数を貼る。
3. 質問に答えると、下書きと添削結果が出る。提出は自分で行う。

## 中身

| ファイル | 役割 |
|---|---|
| `CLAUDE.md` | 入口。読む順番と、個人情報の扱い |
| `.claude/commands/ES作成.md` | 手順はこの1枚だけ |
| `.claude/skills/es-debate/SKILL.md` | 提案役と反論役の1往復の議論 |
| `docs/書き方.md` | 書き方の点検表 |
| `templates/es_facts.md` | 事実の正本の形 |
| `templates/es.md` | ESの保存の形 |
| `tools/charcount.py` | 字数を数える道具 |

企業研究、過去ESの取り込み、面接準備、保存先の管理は、このリポジトリの仕事ではない。
必要になったときに、別の作業として行う。

## 字数の数え方

改行は数えず、空白は1字として数える。
`python -m tools.charcount <上限> [file]`

## 個人の情報について

氏名、ES本文、正本は `people/` にだけ置く。`people/` は `.gitignore` 済みで、コミットしない。
