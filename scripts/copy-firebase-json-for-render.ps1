param(
    [string]$FirebaseKeyPath = "$env:USERPROFILE\Downloads\firebase-key.json"
)

if (!(Test-Path $FirebaseKeyPath)) {
    Write-Host "No encuentro el archivo: $FirebaseKeyPath" -ForegroundColor Red
    exit 1
}

$json = Get-Content $FirebaseKeyPath -Raw -Encoding UTF8
$jsonCompact = ($json | ConvertFrom-Json | ConvertTo-Json -Compress)
$jsonCompact | Set-Clipboard

Write-Host "Listo: el JSON compacto está copiado al portapapeles." -ForegroundColor Green
Write-Host "Pégalo en Render como FIREBASE_CREDENTIALS_JSON."
