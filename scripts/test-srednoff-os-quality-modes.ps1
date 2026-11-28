param(
    [string]$ProjectPath = "."
)

$ErrorActionPreference = "Stop"

$Root = (Resolve-Path -LiteralPath $ProjectPath).Path
$QualityScript = Join-Path $Root "scripts\srednoff-os-quality-mode.ps1"
$ModeRouter = Join-Path $Root "scripts\srednoff-os-mode-router.ps1"
$ConfigPath = Join-Path $Root ".codex\srednoff-os\quality-modes.json"
$FixturesPath = Join-Path $Root "evals\srednoff-os-quality-mode-fixtures.json"

foreach ($Path in @($QualityScript, $ModeRouter, $ConfigPath, $FixturesPath)) {
    if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) {
        throw "Missing quality mode test dependency: $Path"
    }
}

$Config = Get-Content -LiteralPath $ConfigPath -Raw -Encoding UTF8 | ConvertFrom-Json
$ModeNames = @($Config.modes | ForEach-Object { $_.name })
foreach ($ExpectedMode in @("fast", "standard", "production", "critical")) {
    if ($ModeNames -notcontains $ExpectedMode) {
        throw "Missing quality mode metadata: $ExpectedMode"
    }
}

$Fixtures = Get-Content -LiteralPath $FixturesPath -Raw -Encoding UTF8 | ConvertFrom-Json
$Passed = 0
foreach ($Fixture in $Fixtures) {
    $Quality = & $QualityScript -Brief ([string]$Fixture.brief) -ConfigPath $ConfigPath -Json | ConvertFrom-Json
    if ($Quality.quality_mode -ne $Fixture.expectedQualityMode) {
        throw "Fixture $($Fixture.id) failed quality_mode: got $($Quality.quality_mode)"
    }
    if ($Quality.budget -ne $Fixture.expectedBudget) {
        throw "Fixture $($Fixture.id) failed budget: got $($Quality.budget)"
    }
    if ([int]$Quality.max_capabilities -ne [int]$Fixture.expectedMax) {
        throw "Fixture $($Fixture.id) failed max: got $($Quality.max_capabilities)"
    }

    $Router = & $ModeRouter -Brief ([string]$Fixture.brief) -Json | ConvertFrom-Json
    if ($Router.quality_mode -ne $Fixture.expectedQualityMode) {
        throw "Router fixture $($Fixture.id) failed quality_mode: got $($Router.quality_mode)"
    }
    if ($Router.budget -ne $Fixture.expectedBudget) {
        throw "Router fixture $($Fixture.id) failed budget: got $($Router.budget)"
    }
    if ([int]$Router.max_capabilities -ne [int]$Fixture.expectedMax) {
        throw "Router fixture $($Fixture.id) failed max: got $($Router.max_capabilities)"
    }
    $Passed++
}

$God = & $ModeRouter -Brief "GOD MODE: inspect" -Json | ConvertFrom-Json
if ($God.mode -ne "god" -or $God.budget -ne "deep" -or $God.turbo -or
    $God.validation_gates -notcontains "independent-review" -or
    $God.validation_gates -notcontains "security-risk-review" -or
    $God.validation_gates -notcontains "rollback-review" -or
    -not $God.safety.production_confirmation_required) {
    throw "Explicit GOD MODE did not preserve budget and safety gates"
}
$Combined = & $ModeRouter -Brief "GOD MODE: TURBO" -Json | ConvertFrom-Json
if ($Combined.mode -ne "god" -or -not $Combined.turbo -or $Combined.budget -ne "turbo" -or
    $Combined.validation_gates -notcontains "rollback-review") {
    throw "GOD MODE and TURBO must compose"
}
foreach ($Mention in @('Document GOD MODE usage', '> GOD MODE: change', 'GOD MODE handbook')) {
    $Passive = & $ModeRouter -Brief $Mention -Json | ConvertFrom-Json
    if ($Passive.god_mode) { throw "Passive mention activated GOD MODE: $Mention" }
}
$DomainRouter = Join-Path $Root "scripts\srednoff-os-domain-router.ps1"
$Domain = & $DomainRouter -ProjectPath $Root -Brief "GOD MODE: audit" -Json | ConvertFrom-Json
if (-not $Domain.god_mode -or $Domain.skill_packs -notcontains "staff-debugger-agent" -or
    $Domain.validation_gates -notcontains "red-green") {
    throw "Domain router lost GOD MODE selection or gates"
}
$ContractDomain = & $DomainRouter -ProjectPath $Root -Brief "GOD MODE: SDK compatibility" -Json | ConvertFrom-Json
if ($ContractDomain.skill_packs -notcontains "api-contract-test-generator" -or
    $ContractDomain.skill_packs -notcontains "cross-language-test-gate" -or
    $Domain.skill_packs -contains "api-contract-test-generator") {
    throw "GOD MODE contract skills must remain conditional"
}
$UpstreamDomain = & $DomainRouter -ProjectPath $Root -Brief "GOD MODE: MCP CI diagnosis" -Json | ConvertFrom-Json
if ($UpstreamDomain.skill_packs -notcontains "source-first-api-verifier" -or
    $UpstreamDomain.skill_packs -notcontains "pr-review-response-agent" -or
    $Domain.skill_packs -contains "pr-review-response-agent") {
    throw "Upstream engineering routes must remain conditional"
}
Write-Output "Srednoff OS quality mode evals passed: $Passed/$($Fixtures.Count); GOD MODE routing passed"
