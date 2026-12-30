param([Parameter(Mandatory=$true)][ValidateRange(1,12)][int]$Jalon)
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
conda run --no-capture-output -n spaceguard-py311 python -u -m spaceguard.jalons $Jalon
if ($LASTEXITCODE -ne 0) { throw "Jalon $Jalon a échoué." }
