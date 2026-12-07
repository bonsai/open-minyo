# Agent Handover

## Repository State
- **Current commit**: `4475d0e` - "chore: add metadata and generator script"
- **Branch**: master
- **Remote**: `https://github.com/bonsai/open-minyo.git`
- **Working tree**: Clean

## Folder Organization Structure
The project folders have been reorganized into meaningful categories:

- `images/` - Image files (14 Kainan region images + other images)
- `letters/` - Letter documents
- `media/` - Video and audio files (5 .mp4 + 1 .mp3)
- `presentations/` - Presentation documents, PDFs, scripts
- `games/` - Game audio file

Original Japanese folder names (`和歌山海南`, `お手紙`, `ゲーム`, `画像`, `音源`, `バンド`) have been relocated under these new category folders.

## Generated Files
- `metadata.json` - Comprehensive metadata (180 files across 8 folders) with file categorization
- `generate_metadata.py` - Script to regenerate metadata.json

## Git History
```
4475d0e chore: add metadata and generator script
96834e3 repo-map: azemichi editor pathを tools/editor/ に修正
8689f5a 和歌山自治体アンケート計画を記録（民謡デジタルデータ所在）
729b8e4 自治体アンケート和歌山版・奈良版を作成し記録（1919データ前提）
```

## Next Steps for Agents
- Metadata structure is documented in `metadata.json`
- Folder reorganization is complete
- Files are categorized by type (image, audio, video, document, code, other)
- `generate_metadata.py` can regenerate metadata if files are added/changed