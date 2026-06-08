param(
    [string]$FirebaseKeyPath = "$env:USERPROFILE\Downloads\firebase-key.json"
)

$backendDir = Join-Path $PSScriptRoot "..\backend"
$envPath = Join-Path $backendDir ".env"

if (!(Test-Path $FirebaseKeyPath)) {
    Write-Host "No encuentro el archivo: $FirebaseKeyPath" -ForegroundColor Red
    Write-Host "Guarda tu clave Firebase como firebase-key.json en Descargas o pasa la ruta así:"
    Write-Host ".\scripts\create-backend-env.ps1 -FirebaseKeyPath 'C:\ruta\firebase-key.json'"
    exit 1
}

$json = Get-Content $FirebaseKeyPath -Raw -Encoding UTF8
$jsonCompact = ($json | ConvertFrom-Json | ConvertTo-Json -Compress)

@"
APP_ENV=development
CORS_ORIGINS=http://localhost:4200
FIREBASE_CREDENTIALS_JSON=$jsonCompact
"@ | Set-Content $envPath -Encoding UTF8

Write-Host "Listo: se creó backend/.env" -ForegroundColor Green
Write-Host "No subas backend/.env a GitHub."
