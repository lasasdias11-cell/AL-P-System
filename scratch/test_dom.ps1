Add-Type -AssemblyName System.Windows.Forms
$wb = New-Object System.Windows.Forms.WebBrowser
$wb.ScriptErrorsSuppressed = $false

$errors = @()
$handler = [System.Windows.Forms.HtmlElementErrorEventHandler]{
    param($sender, $e)
    $errors += "JS Error at line $($e.LineNumber): $($e.Description)"
    $e.Handled = $true
}
$wb.add_Error($handler)

$html = Get-Content -Path "index.html" -Raw
$wb.DocumentText = $html

# Wait for document to load
$start = Get-Date
while ($wb.ReadyState -ne [System.Windows.Forms.WebBrowserReadyState]::Complete -and ((Get-Date) - $start).TotalSeconds -lt 5) {
    [System.Windows.Forms.Application]::DoEvents()
    Start-Sleep -Milliseconds 100
}

Write-Host "ReadyState: $($wb.ReadyState)"
if ($errors.Count -gt 0) {
    Write-Host "Errors captured:"
    $errors | ForEach-Object { Write-Host "  $_" }
} else {
    Write-Host "No document-level errors."
}
