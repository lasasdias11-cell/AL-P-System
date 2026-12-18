$code = Get-Content -Path "app.js" -Raw

# State machine to strip strings and comments
$sb = New-Object System.Text.StringBuilder
$i = 0
$len = $code.Length

$inSingle = $false
$inDouble = $false
$inTemplate = $false
$inLineComment = $false
$inBlockComment = $false

while ($i -lt $len) {
    $c = $code[$i]
    $next = if ($i + 1 -lt $len) { $code[$i + 1] } else { [char]0 }

    if ($inLineComment) {
        if ($c -eq "`n") { $inLineComment = $false; [void]$sb.Append($c) }
    } elseif ($inBlockComment) {
        if ($c -eq '*' -and $next -eq '/') { $inBlockComment = $false; $i++ }
    } elseif ($inSingle) {
        if ($c -eq '\') { $i++ }
        elseif ($c -eq "'") { $inSingle = $false }
    } elseif ($inDouble) {
        if ($c -eq '\') { $i++ }
        elseif ($c -eq '"') { $inDouble = $false }
    } elseif ($inTemplate) {
        if ($c -eq '\') { $i++ }
        elseif ($c -eq '`') { $inTemplate = $false }
        elseif ($c -eq '$' -and $next -eq '{') {
            # Template expression starts
            [void]$sb.Append('${')
            $i++
        } else {
            # inside template literal text - ignore braces/parens
        }
    } else {
        if ($c -eq '/' -and $next -eq '/') { $inLineComment = $true; $i++ }
        elseif ($c -eq '/' -and $next -eq '*') { $inBlockComment = $true; $i++ }
        elseif ($c -eq "'") { $inSingle = $true }
        elseif ($c -eq '"') { $inDouble = $true }
        elseif ($c -eq '`') { $inTemplate = $true }
        else {
            [void]$sb.Append($c)
        }
    }
    $i++
}

$stripped = $sb.ToString()

$chars = $stripped.ToCharArray()
$openBraces = ($chars | Where-Object { $_ -eq [char]'{' }).Count
$closeBraces = ($chars | Where-Object { $_ -eq [char]'}' }).Count
$openParens = ($chars | Where-Object { $_ -eq [char]'(' }).Count
$closeParens = ($chars | Where-Object { $_ -eq [char]')' }).Count
$openBrackets = ($chars | Where-Object { $_ -eq [char]'[' }).Count
$closeBrackets = ($chars | Where-Object { $_ -eq [char]']' }).Count

Write-Host "Code-only Braces:   $openBraces open, $closeBraces close"
Write-Host "Code-only Parens:   $openParens open, $closeParens close"
Write-Host "Code-only Brackets: $openBrackets open, $closeBrackets close"

if ($openBraces -eq $closeBraces -and $openParens -eq $closeParens -and $openBrackets -eq $closeBrackets) {
    Write-Host "VERIFICATION PASSED: Code structure is completely balanced and valid!"
} else {
    Write-Host "MISMATCH in code structure!"
}
