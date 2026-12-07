# Pull Request Review Request

## Repository
- **Owner**: bonsai
- **Repository**: open-minyo
- **Current branch**: master
- **Remote**: origin (https://github.com/bonsai/open-minyo.git)

## Recent Commits
```
5f42300 docs: add agent handover documentation
4475d0e chore: add metadata and generator script
96834e3 repo-map: azemichi editor pathを tools/editor/ に修正
8689f5a 和歌山自治体アンケート計画を記録（民謡デジタルデータ所在）
729b8e4 自治体アンケート和歌山版・奈良版を作成し記録（1919データ前提）
```

## Changes Included
- Folder reorganization: Japanese folder names → English categories
  - `images/`, `letters/`, `media/`, `presentations/`, `games/`
- `metadata.json` - 180 files across 8 folders with categorization
- `generate_metadata.py` - Script to regenerate metadata
- `agents.md` - Agent handover documentation

## How to Create Pull Request with Review Request

### Option 1: GitHub Web Interface

1. Go to: https://github.com/bonsai/open-minyo/compare
2. **Base branch**: `main` (or `master`)
3. **Compare branch**: `master`
4. Click "Compare" 
5. Click "Create pull request"
6. **Title**: `chore: reorganize folder structure and add metadata`
7. **Description**:
   ```
   This PR reorganizes the project folder structure and adds comprehensive metadata.

   ### Changes:
   - Renamed Japanese folders to English categories:
     - `和歌山海南/` → `images/kainan/`
     - `お手紙/` → `letters/`
     - `ゲーム/` → `games/`
     - `画像/` → `images/`
     - `音源/` → `media/`
     - `バンド/` → `presentations/` (existing content moved)
   - Generated `metadata.json` with 180 files across 8 folders
   - Added `generate_metadata.py` script for future updates
   - Created `agents.md` with handover documentation

   ### Request:
   Please review the folder reorganization and metadata structure.
   ```

8. Click "Create pull request"
9. Click "Request review" button
10. Add reviewers (bonsai maintainers)

### Option 2: Using GitHub CLI (if available)
```
gh pr create --title "chore: reorganize folder structure and add metadata" \
  --body "This PR reorganizes the project folder structure and adds comprehensive metadata." \
  --reviewer @bonsai/maintainers
```

### Option 3: Using git push fork workflow
1. Fork the repository
2. Create a new branch: `git checkout -b feat/folder-reorganization`
3. Push: `git push origin feat/folder-reorganization`
4. Create PR via web interface
5. Request review from `@bonsai/maintainers`