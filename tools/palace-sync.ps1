# Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | 2026-12-31
# Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0

<#
.SYNOPSIS
    DSOM Palace Sync Tool v2.0 (PowerShell)

.DESCRIPTION
    Reads the git commit history and generates an OKF v0.2 Palace Update Proposal -
    a structured Markdown file mapping each commit to the relevant Palace Room.
    The AI then reviews this proposal and updates the corresponding closet.md files.

    Modes:
      Default (EOD Batch): Reads commits since the last sync marker.
      -Backfill           : Reads the FULL git history from day zero.
      -Since <ref>        : Reads commits since a specific Git revision or date.
      -Output <path>      : Writes proposal to custom path without updating marker.

.PARAMETER Backfill
    Switch to enable full history backfill mode.

.PARAMETER Since
    Optional Git revision or date passed to git log.

.PARAMETER Output
    Optional custom output path (leaves .palace-sync-marker untouched).

.EXAMPLE
    .\tools\palace-sync.ps1              # EOD batch sync
    .\tools\palace-sync.ps1 -Backfill    # Full history backfill

.NOTES
    Author:  Harisfazillah Jamel (LinuxMalaysia)
    Partner: Generated with assistance from Google Antigravity
    Version: v2.0
    License: GNU GPL v3.0 or later
#>

[CmdletBinding()]
param(
    [switch]$Backfill,
    [string]$Since = "",
    [string]$Output = ""
)

$ErrorActionPreference = "Stop"
$VERSION = "v2.0"
$MODE = if ($Backfill) { "BACKFILL" } else { "EOD" }

# --- Setup ---
try {
    $RepoRoot = (git rev-parse --show-toplevel 2>$null).Trim()
} catch { $RepoRoot = $null }

if (-not $RepoRoot) {
    Write-Host "  [ERROR] Not in a Git repository." -ForegroundColor Red
    exit 1
}

$BrainDir      = Join-Path (Join-Path $RepoRoot ".agents") "brain"
$PalaceDir     = Join-Path $BrainDir "wings"
$Registry      = Join-Path $BrainDir "palace_registry.md"
$MarkerFile    = Join-Path $BrainDir ".palace-sync-marker"
$DateStamp     = Get-Date -Format "yyyy-MM-dd"
$TimeStamp     = Get-Date -Format "yyyy-MM-dd_HHmm"
$IsoTimestamp  = (Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ")
$ProposalFile  = if ($Output) { $Output } else { Join-Path $BrainDir "palace_update_proposal_${TimeStamp}.md" }

Write-Host ""
Write-Host "  ======================================================================" -ForegroundColor Cyan
Write-Host "  🏛️ DSOM Palace Sync Tool - $VERSION" -ForegroundColor Cyan
Write-Host "  Mode: $MODE" -ForegroundColor Cyan
Write-Host "  Date: $DateStamp" -ForegroundColor Cyan
Write-Host "  ======================================================================" -ForegroundColor Cyan
Write-Host ""

# --- Path-to-Room Mapping ---
function Get-PalaceRoom {
    param([string]$FilePath)

    if ($FilePath -imatch "council") {
        return @{ Wing="wing_dsom_core"; Hall="hall_facts"; Room="room_council_governance" }
    }
    if ($FilePath -match "^(playbooks|inventory|roles|vault)/|^ansible\.cfg$") {
        return @{ Wing="wing_dsom_core"; Hall="hall_events"; Room="room_sovereign_fabric_v9_8" }
    }
    if ($FilePath -match "^\.agents/brain/") {
        return @{ Wing="wing_dsom_core"; Hall="hall_events"; Room="room_brain_artifacts" }
    }
    if ($FilePath -match "^(CHANGELOG|HISTORY)\.md$") {
        return @{ Wing="wing_dsom_core"; Hall="hall_events"; Room="room_ledger" }
    }
    if ($FilePath -match "^(tools|scripts|tests|\.github)/|^(package(-lock)?\.json|pyproject\.toml|uv\.lock|\.markdownlint\.json|\.readthedocs\.yaml|render\.yaml)$") {
        return @{ Wing="wing_dsom_core"; Hall="hall_facts"; Room="room_tooling" }
    }
    if ($FilePath -match "^(\.agents/(skills|rules|workflows|AGENTS\.md)|docs/|docs-source/|templates/|references/)|^(AGENTS|CLAUDE|README|SUMMARY|START-HERE|LEGAL-NOTICE|SECURITY)\.md$|^(llms\.txt|mkdocs\.yml|plugin\.json|mcp\.json|\.cursorrules)$") {
        return @{ Wing="wing_dsom_core"; Hall="hall_facts"; Room="room_dsom_protocol" }
    }
    return @{ Wing="wing_dsom_core"; Hall="hall_discoveries"; Room="room_uncategorised" }
}

# --- Determine git log range ---
$GitSinceArg = ""
$SinceLabel  = ""

if ($Since) {
    $null = git -C $RepoRoot rev-parse --verify "$($Since)^{commit}" 2>$null
    if ($LASTEXITCODE -eq 0) {
        Write-Host "  🔍 Custom range: scanning commits since $Since..." -ForegroundColor Yellow
        $GitSinceArg = "$($Since)..HEAD"
    } else {
        Write-Host "  🔍 Custom date range: scanning commits since $Since..." -ForegroundColor Yellow
        $GitSinceArg = "--since=$Since"
    }
    $SinceLabel = $Since
} elseif ($MODE -eq "BACKFILL") {
    Write-Host "  📚 Backfill mode: scanning FULL git history..." -ForegroundColor Yellow
    $SinceLabel = "the beginning of the project"
} else {
    if (Test-Path $MarkerFile) {
        $LastHash = (Get-Content $MarkerFile -Raw).Trim()
        if ($LastHash -match "^[0-9a-f]{40}$") {
            Write-Host "  🔍 EOD mode: scanning commits since last sync ($($LastHash.Substring(0,7)))..." -ForegroundColor Yellow
            $GitSinceArg = "$($LastHash)..HEAD"
            $SinceLabel  = $LastHash
        } else {
            Write-Host "  ⚠️  Marker file contains invalid hash. Running full scan..." -ForegroundColor Yellow
            $SinceLabel = "re-initialisation"
        }
    } else {
        Write-Host "  ⚠️  No sync marker found. Running full scan for first-time setup..." -ForegroundColor Yellow
        $SinceLabel = "the beginning (first run)"
    }
}

Write-Host ""

# --- Collect commits ---
$GitArgs = @("log", "--pretty=format:%H|%as|%s", "--name-only", "--diff-filter=ACMR")
if ($GitSinceArg) { 
    $GitArgs += $GitSinceArg 
} else {
    if ($MODE -ne "BACKFILL") {
        # If no marker and not backfill, we might want to default to today or something, 
        # but for safety, the original logic was full history.
    }
}

$CommitLog = git -C $RepoRoot @GitArgs 2>$null

if (-not $CommitLog) {
    Write-Host "  ✅ No new commits to process since $SinceLabel." -ForegroundColor Green
    exit 0
}

# Get the latest HEAD hash to update the marker later
$CurrentHead = (git -C $RepoRoot rev-parse HEAD).Trim()

Write-Host "  📝 Building Palace Update Proposal..." -ForegroundColor Cyan

# --- Build proposal header ---
$ProposalName = Split-Path $ProposalFile -Leaf
$ProposalLines = [System.Collections.Generic.List[string]]::new()
$ProposalLines.Add("---")
$ProposalLines.Add("okf_version: 0.2")
$ProposalLines.Add("type: spatial_manifest")
$ProposalLines.Add("title: `"🏛️ Palace Update Proposal ($DateStamp)`"")
$ProposalLines.Add("timestamp: `"$IsoTimestamp`"")
$ProposalLines.Add("description: `"Automated Palace room sync proposal generated during EOD ritual.`"")
$ProposalLines.Add("topics: [`"dsom`", `"palace-sync`", `"spatial-memory`", `"proposal`", `"okf`"]")
$ProposalLines.Add("resource: `"/.agents/brain/$ProposalName`"")
$ProposalLines.Add("sources: [{author: `"Harisfazillah Jamel (LinuxMalaysia)`", id: palace-registry, resource: `"/.agents/brain/palace_registry.md`", title: `"Palace Registry: Sovereign Retrieval Map`", type: architecture_concept, url: `"https://github.com/linuxmalaysia/deep-state-of-mind-for-my-ai/blob/main/.agents/brain/palace_registry.md`"}]")
$ProposalLines.Add("status: draft")
$ProposalLines.Add("generated: {by: `"tools/palace-sync.ps1`", timestamp: `"$IsoTimestamp`"}")
$ProposalLines.Add("stale_after: `"$DateStamp`"")
$ProposalLines.Add("spec_version: `"0.2`"")
$ConceptStamp = $TimeStamp -replace '-', '_'
$ProposalLines.Add("concept_id: palace_update_proposal_${ConceptStamp}")
$ProposalLines.Add("verified: false")
$ProposalLines.Add("---")
$ProposalLines.Add("# 🏛️ Palace Update Proposal")
$ProposalLines.Add("")
$ProposalLines.Add("> **Generated:** $TimeStamp  ")
$ProposalLines.Add("> **Mode:** $MODE  ")
$ProposalLines.Add("> **Scope:** Commits since $SinceLabel  ")
$ProposalLines.Add("> **Status:** PENDING AI REVIEW - Do not commit until closets are updated.")
$ProposalLines.Add("")
$ProposalLines.Add("---")
$ProposalLines.Add("")
$ProposalLines.Add("## 📋 Instructions for AI")
$ProposalLines.Add("")
$ProposalLines.Add("For each entry below:")
$ProposalLines.Add("1. Read the **Commit Subject** and **Files Changed**.")
$ProposalLines.Add("2. Navigate to the **Target Closet** path listed.")
$ProposalLines.Add("3. Add a concise, high-density entry to that closet's knowledge summary.")
$ProposalLines.Add("4. Cross-link back to this proposal file's date for audit trail.")
$ProposalLines.Add("5. Update ``palace_registry.md`` if a new Room was created.")
$ProposalLines.Add("")
$ProposalLines.Add("---")
$ProposalLines.Add("")

# --- Parse commits ---
$RoomGroups = @{}
$CurrentHash = ""
$CurrentDate = ""
$CurrentMsg  = ""
$CurrentFiles = [System.Collections.Generic.List[string]]::new()

function Process-Commit {
    if (-not $script:CurrentHash) { return }

    $SeenRooms = @{}
    foreach ($f in $script:CurrentFiles) {
        $Mapping  = Get-PalaceRoom -FilePath $f
        $RoomKey  = "$($Mapping.Wing)/$($Mapping.Hall)/$($Mapping.Room)"

        if (-not $script:RoomGroups.ContainsKey($RoomKey)) {
            $script:RoomGroups[$RoomKey] = [System.Collections.Generic.List[string]]::new()
        }

        if (-not $SeenRooms.ContainsKey($RoomKey)) {
            $SeenRooms[$RoomKey] = $true
            $ClosetPath = "wings/$($Mapping.Wing)/$($Mapping.Hall)/$($Mapping.Room)/closet.md"
            $script:RoomGroups[$RoomKey].Add("### ``$($script:CurrentHash.Substring(0,7))`` - $($script:CurrentDate)")
            $script:RoomGroups[$RoomKey].Add("**Subject:** $($script:CurrentMsg)")
            $script:RoomGroups[$RoomKey].Add("**Files:** ``$f``")
            $script:RoomGroups[$RoomKey].Add("**Target Closet:** ``.agents/brain/$ClosetPath``")
            $script:RoomGroups[$RoomKey].Add("")
        } else {
            # Append file to existing entry
            $last = $script:RoomGroups[$RoomKey].Count - 1
            # Find the Files line and append
            for ($i = $script:RoomGroups[$RoomKey].Count - 1; $i -ge 0; $i--) {
                if ($script:RoomGroups[$RoomKey][$i] -match "^\*\*Files:\*\*") {
                    $script:RoomGroups[$RoomKey][$i] += " ``$f``"
                    break
                }
            }
        }
    }
}

foreach ($line in $CommitLog) {
    if ($line -match "^([0-9a-f]{40})\|(\d{4}-\d{2}-\d{2})\|(.+)$") {
        Process-Commit
        $CurrentHash  = $Matches[1]
        $CurrentDate  = $Matches[2]
        $CurrentMsg   = $Matches[3]
        $CurrentFiles = [System.Collections.Generic.List[string]]::new()
    } elseif ($line.Trim() -ne "") {
        $CurrentFiles.Add($line.Trim())
    }
}
Process-Commit

# --- Append grouped rooms to proposal ---
if ($RoomGroups.Count -eq 0) {
    $ProposalLines.Add("*(No file changes detected in the commit range.)*")
} else {
    foreach ($RoomKey in ($RoomGroups.Keys | Sort-Object)) {
        $Parts = $RoomKey.Split("/")
        $ProposalLines.Add("## 🚪 Room: ``$($Parts[2])``")
        $ProposalLines.Add("> **Wing:** ``$($Parts[0])`` | **Hall:** ``$($Parts[1])``")
        $ProposalLines.Add("")
        foreach ($entry in $RoomGroups[$RoomKey]) {
            $ProposalLines.Add($entry)
        }
        $ProposalLines.Add("---")
        $ProposalLines.Add("")
    }
}

# --- Post-review checklist ---
$ProposalLines.Add("")
$ProposalLines.Add("## ✅ Post-Review Checklist")
$ProposalLines.Add("")
$ProposalLines.Add("- [ ] All closets updated with new knowledge")
$ProposalLines.Add("- [ ] ``palace_registry.md`` updated if new Rooms were created")
$ProposalLines.Add("- [ ] This proposal file committed to Git alongside closet updates")
$ProposalLines.Add("")
$ProposalLines.Add("---")
$ProposalLines.Add("*Generated by palace-sync.ps1 $VERSION | DSOM Protocol v11.0*")
$ProposalLines.Add("")
$ProposalLines.Add("---")
$ProposalLines.Add("*Deep State of Mind (DSOM) For My AI Protocol | Harisfazillah Jamel (LinuxMalaysia) | $DateStamp*")
$ProposalLines.Add("*Standard: UK English | DBP-standard Bahasa Melayu Malaysia (Piawai) | GNU General Public License v3.0*")

# --- Write proposal file (BOM-less UTF-8) ---
$Utf8NoBom = [System.Text.UTF8Encoding]::new($false)
[System.IO.File]::WriteAllText($ProposalFile, (($ProposalLines -join "`n") + "`n"), $Utf8NoBom)

# --- Update sync marker ---
if (-not $Output) {
    [System.IO.File]::WriteAllText($MarkerFile, $CurrentHead, $Utf8NoBom)
}

# --- Summary ---
Write-Host ""
Write-Host "  ======================================================================" -ForegroundColor Green
Write-Host "  ✅ Palace Update Proposal generated." -ForegroundColor Green
Write-Host "  ======================================================================" -ForegroundColor Green
Write-Host "  📄 File:  $(Split-Path $ProposalFile -Leaf)" -ForegroundColor Green
Write-Host "  🚪 Rooms: $($RoomGroups.Count) Rooms affected" -ForegroundColor Green
Write-Host "  📍 Path:  $ProposalFile" -ForegroundColor Green
Write-Host ""
Write-Host "  NEXT STEP: Ask your AI to review this proposal and update" -ForegroundColor Cyan
Write-Host "  the corresponding closet.md files in .agents/brain/wings/" -ForegroundColor Cyan
Write-Host "  ======================================================================" -ForegroundColor Green
Write-Host ""
