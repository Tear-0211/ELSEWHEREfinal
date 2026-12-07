Add-Type -AssemblyName System.Drawing
$dir = "C:\Users\26387\Desktop\ELSEWHEREfinal\Materials\images\characters"
$outDir = "C:\Users\26387\Desktop\ELSEWHEREfinal\Materials\images\characters"

function Get-AlphaBBox($bmp) {
  $w = $bmp.Width; $h = $bmp.Height
  $minX = $w; $maxX = 0; $minY = $h; $maxY = 0
  for ($y = 0; $y -lt $h; $y++) {
    for ($x = 0; $x -lt $w; $x++) {
      if ($bmp.GetPixel($x, $y).A -gt 24) {
        if ($x -lt $minX) { $minX = $x }; if ($x -gt $maxX) { $maxX = $x }
        if ($y -lt $minY) { $minY = $y }; if ($y -gt $maxY) { $maxY = $y }
      }
    }
  }
  return @($minX, $minY, $maxX, $maxY)
}

function Compose($srcPath, $dstPath) {
  $CW = 1552; $CH = 2272
  $targetTop = 0.081 * $CH
  $targetBottom = 0.918 * $CH

  $src = [System.Drawing.Bitmap]::FromFile($srcPath)
  $bb = Get-AlphaBBox $src
  $contentH = ($bb[3] - $bb[1]) + 1
  $k = ($targetBottom - $targetTop) / $contentH

  $newW = [int][math]::Round($src.Width * $k)
  $newH = [int][math]::Round($src.Height * $k)

  $scaled = New-Object System.Drawing.Bitmap($newW, $newH, [System.Drawing.Imaging.PixelFormat]::Format32bppArgb)
  $g0 = [System.Drawing.Graphics]::FromImage($scaled)
  $g0.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
  $g0.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality
  $g0.CompositingQuality = [System.Drawing.Drawing2D.CompositingQuality]::HighQuality
  $g0.Clear([System.Drawing.Color]::Transparent)
  $g0.DrawImage($src, (New-Object System.Drawing.Rectangle(0, 0, $newW, $newH)))
  $g0.Dispose()

  $contentCX = (($bb[0] + $bb[2]) / 2.0) * $k
  $dx = ($CW / 2.0) - $contentCX
  $dy = $targetTop - ($bb[1] * $k)

  $canvas = New-Object System.Drawing.Bitmap($CW, $CH, [System.Drawing.Imaging.PixelFormat]::Format32bppArgb)
  $g = [System.Drawing.Graphics]::FromImage($canvas)
  $g.CompositingMode = [System.Drawing.Drawing2D.CompositingMode]::SourceCopy
  $g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
  $g.Clear([System.Drawing.Color]::Transparent)
  $g.DrawImage($scaled, [single]$dx, [single]$dy, [single]$newW, [single]$newH)
  $g.Dispose()

  $canvas.Save($dstPath, [System.Drawing.Imaging.ImageFormat]::Png)
  $canvas.Dispose(); $scaled.Dispose(); $src.Dispose()

  $chk = [System.Drawing.Bitmap]::FromFile($dstPath)
  $bb2 = Get-AlphaBBox $chk
  "{0}: {1}x{2} top={3:P1} bottom={4:P1} left={5:P1} right={6:P1}" -f (Split-Path $dstPath -Leaf), $chk.Width, $chk.Height, ($bb2[1] / $CH), ($bb2[3] / $CH), ($bb2[0] / $CW), (($CW - $bb2[2]) / $CW)
  $chk.Dispose()
}

Compose "$dir\_zw_cut.png" "$outDir\char_zhuwang.png"
Compose "$dir\_yq_cut.png" "$outDir\char_yanqianqian.png"
