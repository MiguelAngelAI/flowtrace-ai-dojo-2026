param([string]$ProjectRoot = (Split-Path $PSScriptRoot -Parent))
$shots = Get-Content -LiteralPath (Join-Path $ProjectRoot 'scenes.json') -Raw -Encoding UTF8 | ConvertFrom-Json
foreach ($shot in $shots) {
 if ($null -ne $shot.audio_directory -and $shot.audio_directory -ne 'audio') {
  throw 'This scene uses separate narration. Use the ElevenLabs importer; the legacy Zira helper will not overwrite audio.'
 }
}
Add-Type -AssemblyName System.Speech
Add-Type -ReferencedAssemblies System.Speech -TypeDefinition @"
using System;
using System.Collections.Generic;
using System.Speech.Synthesis;
public sealed class FlowTraceWord { public string Text; public double StartMs; }
public static class FlowTraceNarration {
 public static FlowTraceWord[] Render(string text, string path) {
  var words = new List<FlowTraceWord>();
  using(var voice = new SpeechSynthesizer()) {
   voice.SelectVoice("Microsoft Zira Desktop"); voice.Rate=1;
   voice.SpeakProgress += (sender, e) => words.Add(new FlowTraceWord {Text=e.Text,StartMs=e.AudioPosition.TotalMilliseconds});
   voice.SetOutputToWaveFile(path, new System.Speech.AudioFormat.SpeechAudioFormatInfo(16000, System.Speech.AudioFormat.AudioBitsPerSample.Sixteen, System.Speech.AudioFormat.AudioChannel.Mono)); voice.Speak(text); voice.SetOutputToNull();
  }
  return words.ToArray();
 }
}
"@
$audioPath = Join-Path $ProjectRoot 'public/audio'
New-Item -ItemType Directory -Path $audioPath -Force | Out-Null
foreach($shot in $shots) {
 $wav = Join-Path $audioPath ($shot.id + '.wav')
 $words = [FlowTraceNarration]::Render($shot.voice, $wav)
 $words | ConvertTo-Json -Depth 3 | Set-Content -LiteralPath (Join-Path $audioPath ($shot.id + '.words.json')) -Encoding UTF8
 Write-Output ('Narrated scene ' + $shot.id)
}
