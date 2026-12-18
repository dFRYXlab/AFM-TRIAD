# AFM TRIAD — Speaking notes

**Deck:** `presentation/AFM-TRIAD-Presentation.pptx` (10 slides, 16:9, editable). These notes match the speaker notes embedded in the PPTX.

## Slide 1

Welcome. AFM TRIAD combines three independent Microscopy Hackathon 3 studies with an optional offline workbench. The overview shows one verified output from each study: a synthetic thermally distorted scan with continuing drift during a flat hold, a real AFM scan degraded by controlled noise, and a force curve reconstructed from five percent of its samples. Each study keeps its own data, methods and limitations.

## Slide 2

Each challenge asks a different question and uses a different kind of evidence. Challenge 2.10 is a synthetic thermal digital twin. Challenge 1.12 evaluates an interpretable quality score on forty real NHF scans and controlled corruptions. Challenge 1.14 measures reconstruction and physical-measurement accuracy on all nine official force-curve files. All three are independent; the workbench is only an integration layer.

## Slide 3

The thermal model is deliberately small and interpretable. Four coupled RC nodes represent stage, holder, scanner and ambient enclosure. Their excess temperatures drive relative tip-sample displacement in X, Y and Z. The distortion is applied at the timestamp of every pixel in a 256 by 256 raster scan, so the result is a warped and height-shifted image rather than a uniform translation.

## Slide 4

The central finding is that a flat stage-temperature plateau is not a flat thermal state. During the 300-second hold the holder continues warming from 30.52 to 34.84 degrees Celsius because the RC network is still relaxing. Vertical drift increases by 56.81 nanometres. This is why the image keeps moving in panel f even though the temperature programme in panel d is constant.

## Slide 5

Challenge 1.12 combines four interpretable components: coherent detail, noise, line and artifact penalties, and consistency. The weighted geometric mean gives a score from zero to one hundred, calibrated only to the median of the real-scan cohort. On a real scan, additive noise drops the score from about 77 and a half to 33 and a half, while heavy blur clearly lowers detail.

## Slide 6

For Challenge 1.14 every force map is split into four row bands and one band is held out entirely. This prevents leakage between training and test curves. At five percent retained samples, ridge-PCA clearly improves curve RMSE over splines. But at ten percent and above, cubic splines preserve peak repulsive force and adhesion better, and from twenty-five percent uniform cubic splines also have the lowest RMSE.

## Slide 7

Validation is concrete. The three challenges pass twenty-seven, forty-eight and forty-five automated tests. The portable workbench passes forty-three of forty-three acceptance checks on the extracted final ZIP with a restricted path. Environment A and B produce identical numerical outputs. The four new posters pass page-size, font-embedding and preview checks. A genuine clean Windows virtual machine test was not performed and is not claimed.

## Slide 8

Taken together, the three modules show three different faces of AFM data quality and measurement reliability: thermal stability, image-content integrity, and preservation of physical measurements after compression. The workbench does not merge them into one scientific claim. It gives the reviewer one offline interface that reuses each validated engine and produces CSV, JSON and HTML exports.

## Slide 9

The limitations are explicit. The thermal twin is synthetic and uncalibrated. The quality score has no verified real labels and known mild-blur and shared-stripe failure modes. The force-curve study is offline only and worst-case curves show large errors. The workbench has not been tested on a genuine clean Windows virtual machine. These boundaries define the future validation agenda.

## Slide 10

To conclude: the thermal twin shows why a flat plateau does not mean image stability; the quality score separates many artifacts but only with explicit failure modes; and force-curve reconstruction depends on whether the goal is curve shape or extracted physical measurements. Everything is available in the public repository and release. Thank you.
