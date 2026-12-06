# Box open-minyo メタデータ目録

- 取得日: 2026-12-06
- 出典: Box `open-minyo` フォルダ（id: 444523365179）。TOY の `C:\Users\dance\Box\open-minyo` に対応。
- 正本: 実物は Box。GitHub には目録のみ置く（大きなメディア実物は入れない）。
- 目録: `box-open-minyo-catalog.jsonl`（20件 = フォルダ2 + ファイル18、合計 51,482,345 bytes）

## 内訳

| 種類 | 件数 | 内容 |
|---|---:|---|
| フォルダ | 2 | `お手紙`、`和歌山海南` |
| 画像 | 16 | `和歌山海南/IMG_20261126_*.jpg` 14件、生成画像 jpg 1件、七福神企画書 png 1件 |
| 音声 | 1 | `kokirikofes.mp3` |
| テキスト | 1 | `お手紙/お手紙_2026-12-06.md`（1,131 bytes） |

## 構造化スキーマ（JSONL 1行 = 1件）

`path` / `box_id` / `type` / `name` / `extension` / `kind`（text・image・audio）/ `size_bytes` / `sha1` / `created_at` / `modified_at` / `source` / `canonical` / `gh_policy`

## 注意

- テキスト層はお手紙1件のみ。bonsai/open-minyo は public repo のため、私的なお手紙の本文は push せず目録のみに留めた。
- 画像・音声の実物は Box が正本で、GitHub には入れていない。
