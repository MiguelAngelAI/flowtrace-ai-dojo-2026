param(
    [string]$CaptureDir = "artifacts/t08/captures/final/run-1",
    [string]$OutputDir = "artifacts/t08/deck/v1"
)
$ErrorActionPreference = "Stop"
$root = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot "../../.."))
$captureRoot = [IO.Path]::GetFullPath((Join-Path $root $CaptureDir))
$outputRoot = [IO.Path]::GetFullPath((Join-Path $root $OutputDir))
if (-not $captureRoot.StartsWith(($root + [IO.Path]::DirectorySeparatorChar), [StringComparison]::OrdinalIgnoreCase)) {
    throw "Captures must stay inside this checkout."
}
if (-not $outputRoot.StartsWith(($root + [IO.Path]::DirectorySeparatorChar), [StringComparison]::OrdinalIgnoreCase)) {
    throw "Output must stay inside this checkout."
}
if (Test-Path -LiteralPath $outputRoot) { throw "Choose a new output directory; existing outputs are preserved." }
$deck = Get-Content -LiteralPath (Join-Path $PSScriptRoot "slides.json") -Raw -Encoding UTF8 | ConvertFrom-Json
foreach ($slideSpec in $deck.slides) {
    if ($slideSpec.image -and -not (Test-Path -LiteralPath (Join-Path $captureRoot $slideSpec.image))) {
        throw "Missing authentic capture: $($slideSpec.image). Run the T08 rehearsal first."
    }
}
if ($deck.slides.Count -ne 8) { throw "Expected exactly eight slides." }
New-Item -ItemType Directory -Path $outputRoot | Out-Null
$renderRoot = Join-Path $outputRoot "slides"
New-Item -ItemType Directory -Path $renderRoot | Out-Null

function Color([string]$hex) {
    return [Convert]::ToInt32($hex.Substring(0,2),16) + 256*[Convert]::ToInt32($hex.Substring(2,2),16) + 65536*[Convert]::ToInt32($hex.Substring(4,2),16)
}
$bg = Color "0B111A"; $fg = Color "E9EFF6"; $muted = Color "A8B7C9"; $accent = Color "9CBFFF"
function Text($slide, [string]$value, [single]$x, [single]$y, [single]$w, [single]$h, [single]$size, [int]$color, [bool]$bold = $false, [string]$font = "Segoe UI") {
    $shape = $slide.Shapes.AddTextbox(1,$x,$y,$w,$h)
    $shape.TextFrame.MarginLeft=0; $shape.TextFrame.MarginRight=0; $shape.TextFrame.MarginTop=0; $shape.TextFrame.MarginBottom=0
    $shape.TextFrame.WordWrap=-1; $shape.TextFrame.AutoSize=0
    $shape.TextFrame.TextRange.Text=$value
    $shape.TextFrame.TextRange.Font.Name=$font
    $shape.TextFrame.TextRange.Font.Size=$size
    $shape.TextFrame.TextRange.Font.Color.RGB=$color
    $shape.TextFrame.TextRange.Font.Bold=$(if($bold){-1}else{0})
    $shape.TextFrame.TextRange.ParagraphFormat.SpaceAfter=0
    $shape.TextFrame.TextRange.ParagraphFormat.SpaceBefore=0
    $shape.TextFrame2.AutoSize=0
    $shape.Width=$w; $shape.Height=$h
    return $shape
}
function Footer($slide, [string]$note) {
    [void](Text $slide $note 48 507 864 22 10.5 $muted)
}
function Notes($slide, [string]$speaker) {
    $slide.NotesPage.Shapes.Placeholders.Item(2).TextFrame.TextRange.Text = $speaker + "`r`n`r`nRecorded release: " + $deck.revision + ". Actual screenshots from " + $CaptureDir + ". No generated product UI."
}

$app = $null; $presentation = $null; $createdEmpty = $false
try {
    $app = New-Object -ComObject PowerPoint.Application
    $createdEmpty = ($app.Presentations.Count -eq 0)
    # WithWindow=0 avoids taking over the user's desktop.
    $presentation = $app.Presentations.Add(0)
    $presentation.PageSetup.SlideWidth=960; $presentation.PageSetup.SlideHeight=540
    $bounds = @()
    foreach ($spec in $deck.slides) {
        $slide = $presentation.Slides.Add($presentation.Slides.Count+1,12)
        $slide.FollowMasterBackground=0; $slide.Background.Fill.Solid(); $slide.Background.Fill.ForeColor.RGB=$bg
        switch ($spec.layout) {
            "cover" {
                [void](Text $slide $spec.subtitle 48 45 864 40 24 $accent $true)
                [void](Text $slide $spec.title 48 155 864 150 48 $fg $true)
                [void](Text $slide $spec.body 48 357 864 55 25 $muted)
                Footer $slide $spec.note
            }
            "principles" {
                [void](Text $slide $spec.title 48 37 864 60 34 $fg $true)
                [void](Text $slide $spec.body 48 118 850 70 23 $muted)
                $x = 48
                foreach ($column in $spec.columns) {
                    [void](Text $slide $column.title $x 241 260 42 28 $accent $true)
                    [void](Text $slide $column.body $x 302 252 150 20 $fg)
                    $x += 302
                }
                Footer $slide $spec.note
            }
            "capture" {
                [void](Text $slide $spec.title 48 37 864 70 32 $fg $true)
                [void](Text $slide $spec.body 48 143 213 345 19 $fg)
                $pic = $slide.Shapes.AddPicture((Join-Path $captureRoot $spec.image),0,-1,282,132,630,354.375)
                $pic.AlternativeText = "Authentic Playwright product capture from release " + $deck.revision + ": " + $spec.image
                Footer $slide $spec.note
            }
            "interfaces" {
                [void](Text $slide $spec.title 48 37 864 60 34 $fg $true)
                [void](Text $slide $spec.body 48 150 410 180 30 $fg $true)
                $y = 162
                foreach ($tool in $spec.tools) {
                    [void](Text $slide $tool 495 $y 415 48 25 $accent $false "Consolas")
                    $y += 80
                }
                [void](Text $slide "Official Python SDK over stdio`nFixed authenticated local backend" 48 375 760 80 21 $muted)
                Footer $slide $spec.note
            }
            "closing" {
                [void](Text $slide $spec.title 48 45 864 125 38 $fg $true)
                [void](Text $slide $spec.body 48 202 864 45 27 $accent $true)
                [void](Text $slide $spec.subtitle 48 282 840 74 22 $fg)
                [void](Text $slide $spec.disclosure 48 398 840 80 16 $muted)
                Footer $slide $spec.note
            }
        }
        Notes $slide $spec.speaker
        foreach ($shape in $slide.Shapes) {
            if ($shape.HasTextFrame -eq -1 -and $shape.TextFrame.HasText -eq -1) {
                $bounds += [pscustomobject]@{slide=$slide.SlideIndex; text=$shape.TextFrame.TextRange.Text; height=$shape.Height; boundHeight=$shape.TextFrame.TextRange.BoundHeight; width=$shape.Width; boundWidth=$shape.TextFrame.TextRange.BoundWidth}
                if ($shape.TextFrame.TextRange.BoundHeight -gt ($shape.Height+2)) { throw "Text overflow on slide $($slide.SlideIndex): $($shape.TextFrame.TextRange.Text); bounds=$($shape.TextFrame.TextRange.BoundHeight), box=$($shape.Height), font=$($shape.TextFrame.TextRange.Font.Size), width=$($shape.Width)" }
                if ($shape.TextFrame.TextRange.BoundWidth -gt ($shape.Width+1)) { throw "Horizontal text overflow on slide $($slide.SlideIndex): $($shape.TextFrame.TextRange.Text)" }
            }
        }
    }
    $pptx = Join-Path $outputRoot "FlowTrace-T08-Pitch.pptx"
    $pdf = Join-Path $outputRoot "FlowTrace-T08-Pitch.pdf"
    $presentation.SaveAs($pptx,24)
    $slideCount = $presentation.Slides.Count
    $presentation.Close(); [void][Runtime.InteropServices.Marshal]::ReleaseComObject($presentation); $presentation = $null
    python (Join-Path $PSScriptRoot "verify_package.py") $pptx $captureRoot
    if ($LASTEXITCODE -ne 0) { throw "Presentation package verification failed." }
    # Reopen the sanitized final package read-only and render that exact deliverable.
    $presentation = $app.Presentations.Open($pptx,-1,0,0)
    if ($presentation.Slides.Count -ne 8) { throw "Final package did not reopen with eight slides." }
    $presentation.SaveAs($pdf,32)
    foreach ($slide in $presentation.Slides) {
        $slide.Export((Join-Path $renderRoot ("slide-{0:D2}.png" -f $slide.SlideIndex)),"PNG",1920,1080)
    }
    $presentation.Close(); [void][Runtime.InteropServices.Marshal]::ReleaseComObject($presentation); $presentation = $null
    $result = [ordered]@{status="PASS"; slides=$slideCount; powerPointVersion=$app.Version; sourceRevision=$deck.revision; editableTextShapes=$bounds.Count; overflow=0; captureDirectory=$CaptureDir; outputDirectory=$OutputDir; outputs=@(@{name="FlowTrace-T08-Pitch.pptx";sha256=(Get-FileHash -LiteralPath $pptx -Algorithm SHA256).Hash.ToLower()},@{name="FlowTrace-T08-Pitch.pdf";sha256=(Get-FileHash -LiteralPath $pdf -Algorithm SHA256).Hash.ToLower()})}
    $result | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $outputRoot "build-report.json") -Encoding UTF8
    $bounds | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath (Join-Path $outputRoot "text-bounds.json") -Encoding UTF8
    $result | ConvertTo-Json -Depth 6
}
finally {
    if ($presentation) { $presentation.Close(); [void][Runtime.InteropServices.Marshal]::ReleaseComObject($presentation) }
    if ($app) {
        if ($createdEmpty -and $app.Presentations.Count -eq 0) { $app.Quit() }
        [void][Runtime.InteropServices.Marshal]::ReleaseComObject($app)
    }
}
