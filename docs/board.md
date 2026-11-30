# 進行ボード ― オープン民謡

> 本書（board.md）が正本です。board.html は同じ内容の書き出しです。
> 各リストは最大7件まで。デプロイは将来 Cloudflare を予定し、今は GitHub に正本を置き、Space と Dropbox で見られるようにしています。
> 更新：2026-12-01

## できたこと（7件）

1. **ボーン化2曲＋3段階動画** ― 海南小唄17手順・海南音頭20手順を紙の振付図からボーンデータ化。「紙→ボーン→アバター→キャラクター」の3段階動画も完成（bonsai/zenkoku-seiha の `bone/`）
2. **5県の曲リストと音源収集** ― 和歌山・愛知・大阪・北海道・奈良、各県10曲以上のリストと音源を収集中（bonsai/zenkoku-seiha の `prefectures/`）
3. **repo 再編** ― ハブ bonsai/open-minyo、民謡レーダー分離 bonsai/minyo-radar、協力者 bonsai/open-minyo-collaborators を新設し、自治体基盤 bonsai/1919 を登録簿に接続
4. **提案資料とプレゼン資料** ― md を正本に PDF まで作成（bonsai/open-minyo の `docs/proposal`、`docs/slides`）。※プレゼン内容は作業仮説として置き、進行にあわせて更新する
5. **サブちゃん説明資料と共有フォルダ** ― A4・4枚の説明資料を作成し、Dropbox /SUB/オープン民謡/ に共有資料を集約
6. **自治体アンケートの設計** ― 質問12問の設計（docs/survey-design.md）と、AIチャット形式の UI/UX 提案＋触れるモック（docs/survey-uiux.md、docs/survey-prototype.html）
7. **交換日記と進行ログの運用開始** ― 開発履歴を交換日記の形で残し（docs/dev-diary.md）、進行は docs/progress.md に記録

## 進行中（2件）

1. **Blender＋three-vrm でアバターの段を作り直し中** ― ボーンデータからアバターが踊る段を、本格的な3Dで作り直している
2. **ご当地ソングの毎朝プレイリスト** ― 名曲じゃんけん（ご当地ソング dig）の蓄積として、1日1県ずつ作成中

## やるべきこと（7件）

1. **名義後援の依頼を送る** ― 候補：民謡協会・岸野さん・中西レモンさん・民謡クルセイダーズ（誰から始めるか判断待ち）
2. **和歌山の現地調査** ― 海南市の窓口から当たる。窓口情報は bonsai/1919 へ追記していく
3. **UDC事務局への質問を送る** ― 下書き完成（docs/udc-secretariat-question.md）、確認待ち
4. **奈良担当を竹村千夏さんに依頼する** ― 協力者 repo に登録済み、依頼はこれから
5. **アンケートの実装** ― 専用 repo を作って実装し、将来 Cloudflare へデプロイする
6. **海南音頭の「要確認」箇所を現地で確認する** ― 判読できなかった箇所を、資料の持ち主や現地で確かめる
7. **民謡フリーペーパーの企画を具体化する** ― 新企画。形を決めていく

## 実装まとめ（repo ごと）

| repo | 実装済みの内容 |
|---|---|
| bonsai/open-minyo | 計画・資料・登録簿（進行管理のハブ） |
| bonsai/zenkoku-seiha | 曲リスト・音源・ボーンデータ・動画（曲と動き） |
| bonsai/minyo-radar | 民謡レーダーアプリ本体 |
| bonsai/kaidou-minyou | 街道・スポットのデータ |
| bonsai/1919 | 自治体データ基盤（自治体・地域通信簿） |
| bonsai/open-minyo-collaborators | 協力者データの枠組み（団体・個人の2層） |
| bonsai/min-yoh-abc | 出版（ZINE MIN'YO ABC の monorepo） |
| bonsai/neo-minyo-land | デプロイ特化（ツールと公開物の実働置き場） |
