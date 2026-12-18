$appContent = Get-Content -Path "app.js" -Raw
$htmlContent = Get-Content -Path "index.html" -Raw

$pattern = "getElementById\(['`"]([a-zA-Z0-9_\-]+)['`"]\)"
$regex = [regex]$pattern
$matches = $regex.Matches($appContent)

$ids = @()
foreach ($m in $matches) {
    $ids += $m.Groups[1].Value
}
$uniqueIds = $ids | Select-Object -Unique

$missing = @()
foreach ($id in $uniqueIds) {
    if (-not ($htmlContent -match "id=['`"]$id['`"]")) {
        $missing += $id
    }
}

Write-Host "Total unique getElementById checked: $($uniqueIds.Count)"
if ($missing.Count -gt 0) {
    Write-Host "Missing IDs ($($missing.Count)): $($missing -join ', ')"
} else {
    Write-Host "SUCCESS: ALL getElementById IDs exist in index.html!"
}

# Check for duplicate function declarations in app.js
$funcPattern = "function\s+([a-zA-Z0-9_]+)\s*\("
$funcRegex = [regex]$funcPattern
$funcMatches = $funcRegex.Matches($appContent)
$funcNames = @()
foreach ($f in $funcMatches) {
    $funcNames += $f.Groups[1].Value
}
$dupFuncs = $funcNames | Group-Object | Where-Object { $_.Count -gt 1 }
if ($dupFuncs) {
    Write-Host "WARNING: Duplicate functions found:"
    foreach ($d in $dupFuncs) {
        Write-Host "  - $($d.Name) ($($d.Count) times)"
    }
} else {
    Write-Host "SUCCESS: 0 duplicate function declarations found!"
}
