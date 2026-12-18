$script = Get-Content -Path "app.js" -Raw

$chars = $script.ToCharArray()
$openBraces = ($chars | Where-Object { $_ -eq [char]'{' }).Count
$closeBraces = ($chars | Where-Object { $_ -eq [char]'}' }).Count
$openParens = ($chars | Where-Object { $_ -eq [char]'(' }).Count
$closeParens = ($chars | Where-Object { $_ -eq [char]')' }).Count
$openBrackets = ($chars | Where-Object { $_ -eq [char]'[' }).Count
$closeBrackets = ($chars | Where-Object { $_ -eq [char]']' }).Count

Write-Host "Braces: $openBraces open, $closeBraces close"
Write-Host "Parens: $openParens open, $closeParens close"
Write-Host "Brackets: $openBrackets open, $closeBrackets close"

if ($openBraces -eq $closeBraces -and $openParens -eq $closeParens -and $openBrackets -eq $closeBrackets) {
    Write-Host "SUCCESS: Perfect bracket, brace, and parenthesis balance!"
} else {
    Write-Host "MISMATCH DETECTED"
}
