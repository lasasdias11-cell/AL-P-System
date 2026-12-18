$listener = New-Object System.Net.HttpListener
$listener.Prefixes.Add("http://127.0.0.1:8765/")
$listener.Start()
Write-Host "Server listening on http://127.0.0.1:8765/"

$edgeProcess = Start-Process -FilePath "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" -ArgumentList @("--headless", "--disable-gpu", "http://127.0.0.1:8765/scratch/test_page.html") -PassThru

$stopTime = (Get-Date).AddSeconds(4)
while ((Get-Date) -lt $stopTime) {
    if ($listener.IsListening) {
        $contextAsync = $listener.BeginGetContext($null, $null)
        if ($contextAsync.AsyncWaitHandle.WaitOne(500)) {
            $context = $listener.EndGetContext($contextAsync)
            $reqPath = $context.Request.Url.LocalPath.TrimStart('/')
            if (-not $reqPath) { $reqPath = "index.html" }
            $filePath = Join-Path (Get-Location) $reqPath
            Write-Host "Requested: $reqPath"
            if (Test-Path $filePath) {
                $bytes = [System.IO.File]::ReadAllBytes($filePath)
                $ext = [System.IO.Path]::GetExtension($filePath)
                $mime = switch ($ext) {
                    ".html" { "text/html; charset=utf-8" }
                    ".js" { "application/javascript; charset=utf-8" }
                    ".css" { "text/css; charset=utf-8" }
                    default { "application/octet-stream" }
                }
                $context.Response.ContentType = $mime
                $context.Response.OutputStream.Write($bytes, 0, $bytes.Length)
            } else {
                $context.Response.StatusCode = 404
            }
            $context.Response.Close()
        }
    }
}

$listener.Stop()
if (-not $edgeProcess.HasExited) { $edgeProcess.Kill() }
Write-Host "Done"
