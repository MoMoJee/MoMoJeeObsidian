# Ultrafast fibre lasers

Martin E. Fermann1 and Ingmar Hartl2

Ultrafast fibre lasers are fundamental building blocks of many photonic systems used in industrial and medical applications as well as for scientific research. Here, we review the essential components and operation regimes of ultrafast fibre lasers and discuss how they are instrumental in a variety of applications. In regards to laser technology, we discuss the present state of the art of large-mode-area fibres and their utilization in high-power, chirped-pulse amplification systems. In terms of commercial applications, we introduce industrial micromachining and medical imaging, and describe emerging applications in the mid-infrared and extreme-ultraviolet spectral regions, as facilitated by frequency shifting induced by fibre frequency combs.

he ability of optical fibres to confine light and send it around bends and loops has fascinated generations of researchers. This fascination manifested itself almost naturally in the medical endoscope, which was developed in the 1950s, becoming the first application of optical fibres1. The development of optical fibres took great strides in the 1960s and 1970s with their application to longdistance data transmission, a technology field that continues to evolve rapidly to this day and for which Charles Kao was awarded the Nobel prize in physics in 20092. The application of optical fibres to lasers, although demonstrated early on3, did not attract very much attention until the development of high-brightness laser-diode pump sources in the 1980s and the demonstration of erbium-doped fibre amplifiers4,5.

Interest in ultrafast fibre lasers initially developed from the demand for increasingly shorter pulses in communications as well as from the adaptability of ultrafast fibre lasers to highly integrated designs, which in the early 1990s distinguished them from the then prevalent ultrafast solid-state lasers6–8. Since those early days, ultrafast fibre lasers have seen continuous development and expansion of their application potential. Today, some 40 companies sell short-pulse fibre lasers for applications as diverse as ophthalmology, micromachining, medical imaging and precision metrology. In particular, fibre-laserbased micromachining is routinely implemented in the fabrication processes for widely used consumer products. New applications of fibre lasers are being continuously developed.

Here, we review some of the salient design concepts that are relevant for present-day, high-performance ultrafast fibre lasers. These encompass amplification schemes, frequency broadening via supercontinuum generation and methods for overcoming the stringent limitations imposed on fibre lasers by nonlinear efects. We then discuss two more recent developments in ultrafast fibre lasers, namely fibre frequency combs and fibre-based extreme-ultraviolet (XUV) sources, before concluding with an overview of current research directions and possible outcomes.

## Basic design concepts and applications

Most ultrafast fibre lasers are based on passively mode-locked fibre oscillators, which are then amplified in several stages to reach the desired output pulse energies. In the commercial realm, Er and Yb fibre lasers dominate, which respectively emit in the 1.55 and 1.05 μm wavelength ranges. Nowadays, a large variety of fibre components are commercially available, which allow all-fibre systems to be constructed and components to be assembled via simple fibre splicing routines. More recently, ultrafast fibre laser research has shifted to the mid-infrared spectral range because of the development of Tm and Ho fibres emitting near 2.0 μm and Er fluoride fibre lasers emitting near 3.0 μm.

![](images/3e6c43f8c89e142acb413787711c70bf65f43357626a0b31eda543cf0e3d74d8.jpg)  
Figure 1 | All-polarization-maintaining, self-starting Yb fibre laser. This configuration can be operated at repetition rates in the range 1.7–10 MHz. An intracavity narrow bandpass filter (BPF) stabilizes the pulses for large intracavity self-phase modulations. WDM, wavelength division multiplexer; LD, laser diode; SMF, single-mode fibre; Yb, Yb-doped fibre. Figure reproduced with permission from ref. 11, © 2012 OSA.

Ultrafast fibre sources for micromachining. For commercial appli cations, fibre oscillators based on polarization-maintaining fibres are highly desirable. Such fibre oscillators typically require saturable absorbers for reliable self-starting operation, and are capable of generating pulse widths down to around 100  fs (ref.  9). Although saturable absorbers can be very robust, each fibre-laser gain medium generally requires a diferent absorber design, which can complicate system construction. Therefore, all-polarization-maintaining-fibre oscillators without semiconductor saturable absorbers have been investigated10. To facilitate self-starting operation in such systems, mode locking has been initiated by inserting an electro-optic modu lator10. Recently, robust, self-starting, all-polarization-maintainingfibre systems that do not have any additional modulators have also been demonstrated11. The design of such an oscillator based on polarization-maintaining Yb fibres is shown in Fig. 1. The oscillator relies on a nonlinear amplifying loop mirror12 for passive pulse amplitude shaping. A notable diference with solid-state-laser oscillators is the presence of a narrow-bandpass optical filter, which stabilizes the pulses in the presence of large levels of intracavity self-phase modulation (>>π). Such systems can achieve repetition rates in the range 1.7–10  MHz, making them ideal for a variety of micromachining applications for which repetition rates of over 10 MHz are generally undesirable because of plasma shielding efects13.

To achieve the largest possible pulse energy, the chirped pulse amplification (CPA) technique is employed14 (see Box 1). With conventional rare-earth-doped fibre amplifiers, which typically have core diameters in the range 5–10 μm, CPA can generate sub-picosecond pulses with pulse energies of around 1 μJ (refs 15,16). Such low pulse energies are suficient for many applications, especially those in ophthalmology17. However, micromachining of dielectrics and metals requires pulse energies in the microjoule to millijoule range18. A driving force for the use of femtosecond pulses in micromachining applications is the superior hole quality achievable in microdrilling compared to that of picosecond and nanosecond pulses19 as well as the faster ablation speed, especially when combined with the use of pulse bursts20.

Fibre lasers capable of generating femtosecond pulses with millijoule pulse energies became possible with the introduction of socalled large-mode-area fibres. Such fibres have also enabled the construction of microjoule-level fibre picosecond pulse sources that do not employ CPA; they can obtain a high spectral quality by using nonlinear spectral compression21. The easiest method of expanding the mode area of optical fibres is to increase the core diameter; this method is efective for core diameters up to 25–50 μm. Although the resulting fibres are multimode in nature, their fundamental mode can be excited by appropriate mode matching at the input22, higherorder-mode filtering via bending23 and/or the insertion of satellite cores, which channel out higher-order modes from the central core structure24. More recently, two other forms of multimode fibres have become popular — leakage channel fibres25 and large-pitch fibres26. They are both derived from earlier photonic-crystal fibre designs consisting of a core surrounded by air holes distributed in a cladding to ensure endlessly single-mode propagation27. Leakage channel fibres and large-pitch fibres are very similar to each other, with the ratio of hole separation or pitch Λ over wavelength λ (Λ/λ) being greater than ten (ref. 28). For high-power-laser applications, the inner cladding of the amplifier fibres is surrounded by a low-index coating for guiding the pump light, enabling nominally lossless guiding of all modes. Stepindex multimode fibres, leakage channel fibres and large-pitch fibres can be designed to preferentially amplify the fundamental mode and to produce higher propagation losses for higher-order modes; that is they produce some mode discrimination in the propagation or amplification process. For example, delocalization of the higher-order core modes into the cladding area has been suggested for mode filtering in large-pitch fibres26. Also, distributed modal filtering by incorporating Ge-doped rings in the fibre cross section has been demonstrated to eficiently suppress higher-order modes29. Alternatively, for leakage channel fibres, the dissipation of higher-order core modes into guided modes of the pump waveguide has been suggested; this can be accomplished by fibre bending or using a non-circular cladding30. In general, such fibres can also be constructed by replacing the air holes with low-index glass31. The additional stress resulting from different glass materials being adjacent to the core region complicates the fibre design. This stress can be used beneficially, for example, in the manufacture of polarization-maintaining fibres, or, as recently demonstrated, in a stress guided fibre with a fundamental mode area of around 50,000 μm2 (ref. 32) (although this fibre was not doped with a rare-earth dopant). The largest mode areas demonstrated to date with doped optical fibres are in the range 5,000–8,000 μm2. Such large mode areas can be achieved in higher-order-mode fibres33 (that is, fibres designed to propagate a high-order LP mode rather than the fundamental mode) and rigid fibre rods34. The increase in the fibre

## Box 1 | Chirped pulse amplification

A prevalent design concept for high-power ultrafast fibre lasers is based on CPA (see Fig. B1). CPA is used to prevent nonlinear processes in the fibre amplifiers to ensure good pulse and spectral quality for pulse energies in the microjoule to millijoule range, as required for micromachining applications. A short-pulse source, typically an integrated mode-locked fibre laser, delivers sub-picosecond pulses, which are stretched by a factor of over 1,000 by chromatic dispersion in several hundred meters of single-mode fibre. As a result, the peak power of the pulses is greatly reduced and the pulses are then linearly amplified in a large-mode-area power amplifier fibre. A pair of difraction gratings is inserted at the output of the power amplifier to reverse the chromatic dispersion induced by the fibre stretcher and to recompress the pulses. To increase the pulse energy, an optical down-counter is inserted to reduce the repetition rate of the oscillator pulses by a factor of 100–1,000. Using current fibre technology, pulse stretching and recompression by up to a factor of 10,000 are feasible, and pulse energies of several millijoules can be generated. Average powers of up to 1 kW have also been achieved, albeit at lower pulse energies.

![](images/a0da32a634f2059d444ae90142b6b86df0455be9e718b88db19e176d6bea8dde.jpg)  
Figure B1 | Principle of CPA in optical fibres.

mode area realized over the past couple of years has resulted in a continuous increase in achievable pulse energies from femtosecond fibre laser systems (see Fig. 2); the highest pulse energy from a single fibre amplifier is currently about 2.2 mJ (ref. 35).

Ultrafast fibre sources for imaging. Another important application area for ultrafast fibre lasers is fluorescence microscopy and imaging. Fluorescence microscopy has traditionally been performed using arc discharge lamps or continuous-wave lasers (such as argon and krypton lasers). The light source is selected such that its output spectrum overlaps with the absorption bands of fluorophores in the blue–green spectral region. The emergence of fibre supercon tinuum sources in recent years36,37 is starting to have a large impact, and they are starting to replace traditional sources. For fluorescence microscopy, the temporal coherence of the supercontinuum is generally unimportant. Narrow spectral lines for exciting certain fluo rophores can be produced by using acousto-optic tunable filters38.

Conveniently, a supercontinuum can be generated using pulse sources with pulse widths in the range 10 ps to 1 ns, and peak powers as low as 10 kW are often suficient to produce octave-spanning continua. Mode-locked fibre oscillators (typically based on Yb) can be conveniently incorporated in fibre supercontinuum sources, although other pulse sources can also be implemented. The pulse sources are then amplified in additional fibre amplifiers, before coupling to a highly nonlinear fibre, such as a photonic-crystal fibre36 or solid-core dispersion-shifted highly nonlinear fibres39. Silica-based photoniccrystal fibres can generate spectral output in the approximate range 350–2,200  nm (ref.  40). The use of fluoride fibres or other materials allows the supercontinuum spectra to be extended to 4,000 nm and beyond41.

![](images/ea78552f7d167077972537765c4e733040ec10942f8fd3d60a4f4a4ac89555e9.jpg)  
Figure 2 | Development of output power over the years. Development of average power (blue circles) and peak power (red circles) for fibrebased chirped pulse amplification systems over time. The maximum peak power from fibre lasers is presently 5.6 GW, although a fibre laser with a multi-terawatt peak power and an average power of over 10 kW has been proposed93. (Figure courtesy of T. Eidam.)

Supercontinuum generation in these fibres is initiated by modulation instability, which breaks up the initial pulse into a series of short \~10-fs pulses. These short soliton pulses then excite frequencyupconverted dispersive waves through four-wave mixing, whereas the solitons themselves are frequency downconverted via the soliton self-frequency shift. The broadest supercontinuum spectra achieved to date can be produced by a process known as soliton trapping, which requires a group-velocity match between the blue and red ends of the generated supercontinuum spectrum42. The various processes involved in picosecond-pulse supercontinuum generation are now reasonably well understood; they have recently been reviewed by, for example, Travers40.

Significant research is also being conducted into the use of fibre sources for terahertz imaging and multiphoton imaging techniques, such as two-photon, third-harmonic and coherent anti-Stokes Raman-scattering microscopy. Commercial applications generally require the development of a system as well as a suitable pulse source. This is exemplified by ongoing eforts to integrate nonlinear microscopy with medical endoscopes for eventual clinical uses. As these applications become more important and are established by clinical trials, fibre solutions are expected to become commercially available in the near future.

## Fibre frequency combs

Basic comb systems. Applications in spectroscopy, precision metrology and optical clocks require or greatly benefit from the ability to control the optical carrier frequency and the carrier phase of ultrafast lasers. Such control has been enabled by the invention of frequency combs, as pioneered by Nobel laureates Ted Hänsch and John Hall43. When controlling the pulse repetition frequency and the carrier phase of a train of mode-locked oscillator pulses, an equidistant optical comb spectrum is obtained that has a comb spacing equal to the oscillator repetition rate $f _ { \mathrm r }$ and that is ofset from zero by the carrier envelope ofset frequency $f _ { \mathrm { c e o } }$ (ref.  44). In contrast to the incoherent supercontinuum sources described above, in frequency combs, $f _ { \mathrm { c e o } }$ can be detected and stabilized in a self-referenced manner via an $f - 2 f$ interferometer based on a coherent octave-spanning supercontinuum. Coherent supercontinuum generation generally requires sources capable of producing pulses with widths smaller than 300 fs. This requirement prevents modulational instability in the supercontinuum generation process and ensures that soliton fission is the dominant spectral broadening mechanism37.

![](images/41b799a4dc03b13daa96558200d96ce2ac60a880d754059e87619a4522b2c84f.jpg)  
Figure 3 | Present mid-infrared spectral power densities from a variety of coherent fibre sources. Optical parametric oscillators (OPOs) produce the highest spectral power densities of coherent fibre sources. Diference-frequency-generation (DFG) sources exploit high-power fibre pump sources, and they can approach the performance of OPOs in conjunction with PPLN-based nonlinear crystals. Coherent mid-infrared supercontinuum (SC) sources are typically based on chalcogenide fibres, which to date have produced very low spectral power densities because of their small core size and low damage threshold. With singly resonant OPOs based on orientation-patterned GaAs rather than PPLN (as used in ref. 57) spectral power densities of over 1 mW nm−1 are expected over the whole mid-infrared spectral range.

Self-referenced frequency combs allow for a phase-coherent link between radio and optical frequencies; that is, they permit the precise generation of individual comb lines with well-defined optical frequencies employing only radiofrequency references or the generation of low-phase-noise radiofrequency frequencies using an optical reference. In an alternative set-up, frequency combs can be used for coherence transfer between optical frequencies. Here, one comb line is phase locked to a narrow-linewidth optical reference laser; this permits the coherence properties of the reference laser to be transferred to all the comb lines. Using optical referencing, optical comb lines with very low phase noise and sub-millihertz relative linewidths45 have been demonstrated. Comb systems with low phase noise and long-term phase stability typically incorporate, for both degrees of freedom (namely, the oscillator repetition rate and the carrier envelope ofset frequency), feedback loops with multiple actuators for slow, long-range control and fast, short-range control. By employing advanced concepts, such as graphene electro-optic absorbers for rapid and intracavity power control46, fibre comb lasers can obtain a comparable $f _ { \mathrm { c e o } }$ phase noise to that of the best Ti:sapphire-based combs.

Fibre frequency comb systems using Er (ref. 47), Yb (ref. 48) and Tm (ref. 49) fibre lasers have been demonstrated. The most popular systems are those based on Er fibre lasers because of the simplicity of their construction. Moreover, by using an Er fibre laser in conjunction with supercontinuum generation, frequency combs can be obtained that cover the whole spectral region contain Yb–Tm gain bands50; fur thermore, such combs have passive carrier phase stability51. In fact, coherent supercontinuum generation can be extended to the whole transparency range of silica fibres (350–2,400  nm). Spectral cover age up to 4,000 nm has been recently demonstrated in chalcogenide fibres52 by using Tm fibre combs as a gate to the mid-infrared spectral range. Er fibre lasers have some limitations when amplification to high average powers is desired; in such a case, Yb fibre frequency combs are advantageous53. Mode-locked fibre lasers operating with a total cavity dispersion of almost zero are preferable for realizing precision control of the comb spectrum. This, and the need for additional actuators to control the cavity length, generally leads to relatively complex cavity construction. However, all-polarization-maintaining, vibration-insensitive fibre frequency combs designed to withstand rocket launches have recently been reported54, boding well for the future use of this technology in actual industrial applications.

Infrared frequency conversion techniques for frequency combs. Both diference frequency generation and optical parametric oscillators (OPOs) can be used to extend the frequency coverage of frequency combs to the mid-infrared spectral range. Diference frequency generation has the additional advantage that it removes the dependence of the comb on $f _ { \mathrm { c e o } }$ (ref. 55). Diference frequency generation combs can produce output powers of up to several milliwatts in the spectral range 3–14  μm (ref.  56). Popular nonlinear crystals include periodically poled lithium niobate (PPLN), GaSe and orientation-patterned GaAs.

The increased complexity of OPOs is partially compensated by the much higher powers they can produce. OPO combs generally require three degrees of freedom to be controlled using three feedback loops — typically two feedback loops to control the cavity lengths of the OPO and the pump laser and an additional feedback loop to control the pump laser gain or loss57. Several control schemes are possible that have error signals generated by, for example, interference of parasitic upconversion outputs within the OPO with an additional fibre supercontinuum generated by the pump laser57.

Output powers of up to 1 W have been generated in the spectral range 2.5–4.0 μm using an Yb fibre comb system and a PPLN-based singly resonant OPO57. A particularly interesting variation of the OPO scheme is doubly resonant OPOs58, which allow the reduction of the OPO threshold to pulse energies as low as 100 pJ and lower, providing some hope for compact field-deployable systems. Doubly resonant orientation-patterned GaAs-based OPOs have produced spectral output in the range 2.6–6.1 μm (ref. 59). The extension of the OPO outputs to the 10-μm wavelength range is also compatible with current designs.

Another way to extend the output of frequency combs to the midinfrared spectral range is to use a system based on optical parametric amplifiers. Such systems have the big advantage of not requiring an additional resonant cavity. Unfortunately, to date, the high pulse energies required for an optical parametric amplifier (\~50–100 nJ)60 have been a limiting factor. The mid-infrared output power spectral density for various system schemes is summarized in Fig. 3.

Frequency comb applications. Frequency combs have had a big impact on optical clocks and on precision measurements of optical frequency transitions and natural constants; these applications have been recently reviewed by Diddams61 and Newbury62. It is outside the scope of this Review to discuss all these applications; instead, we concentrate on infrared spectroscopy and trace gas detection in the infrared. This is a typical instrumentation application; it has the potential to augment or replace photoacoustic spectroscopy or mass spectrometry in some applications.

We can distinguish comb-assisted frequency comb spectroscopy and broadband comb spectroscopy. In comb-assisted spectroscopy, the coherence of a master laser is transferred to a slave laser at a different frequency via a broadband frequency comb, and the slave is then used to perform the actual spectroscopic measurements63. Such a transfer of coherence can readily be performed without $f _ { \mathrm { c e o } }$ frequency control64 of the comb laser and even without $f _ { \mathrm { c e o } }$ frequency and repetition rate control63 when using the comb laser as a transfer oscillator65. Particularly attractive is the use of frequency combs in combination with quantum cascade lasers for mid-infrared or terahertz spectroscopy for measuring rovibrational and rotational molecular transitions64. Cavity-enhanced spectroscopy is implemented to obtain the highest possible sensitivity. A detection sensitivity of less than 50 parts per quadrillion for the C14 isotopologue has recently been demonstrated for saturated cavity ring-down spectroscopy66. Incoherent supercontinuum sources have also been used for cavity-enhanced spectroscopy, albeit with a much lower sensitivity; the simplicity of such incoherent schemes is certainly attractive67.

![](images/95997d883d61240fef47d8b763e84cd364a21ccabc1811531abc0e8474604024.jpg)  
Figure 4 | Experimental set-up for intracavity high-harmonic generation using a high-power Yb fibre comb as the pump laser. Using an average pump power of 30 W, intracavity power levels of 8 kW and peak intracavity intensities of up to $8 \times 1 0 ^ { 1 3 }$ W cm−2 are achievable. By using a pierced mirror for output coupling instead of an XUV grating (shown in this figure), harmonics up to 91st order have been observed in a similar system. (Figure courtesy of J. Ye.)

Unlike comb-assisted spectroscopy, which uses only a single spectral line, broadband comb spectroscopy fully exploits the thousands of narrow spectral lines that typically make up a mid-infrared comb spectrum. The advantages this confers possibly justify the extra cost of a comb system compared to more traditional broadband spectroscopy instruments such as conventional Fourier-transform infrared spectrometers and mass spectrometers. High-finesse enhancement cavities are generally required to maximize the sensitivity. The disper sion of such cavities typically limits the spectral detection bandwidth to less than 1,000 cm−1. Larger detection bandwidths may be achievable using intracavity OPO spectroscopy in which optical parametric oscillation ensures that all comb modes are automatically phase coherent68; however, the limited finesse of OPOs has so far limited their sensitivity. Foltynowicz et $a l . ^ { 6 9 }$ have recently reviewed the tech niques employed in broadband cavity-enhanced comb spectroscopy. A complication resulting from the use of enhancement cavities are thermal and acoustic variations of the cavity length. Ideally, the cavity length should be phase locked to the frequency comb with a high precision to enable stable spectroscopic measurements. However, high sensitivity absorption measurements can still be obtained by using simpler dither lock configurations70,71.

At present, broadband comb spectroscopy is typically implemented for the simultaneous measurement of many volatile organic compounds, such as those in human breath72. An interesting feature of comb spectroscopy is the possibility of resolving individual comb lines, potentially allowing a resolution limited only by the linewidth of the comb lines. It is possible to resolve comb lines by, for example, using highly dispersive optical elements, such as virtually imaged phase arrays, with frequency combs operating at gigahertz repetition rates73.

Dual-comb systems can be used for LIDAR applications74 and applications that do not require extremely high sensitivities. Such systems are essentially the comb equivalent of conventional Fouriertransform infrared spectrometers75. A useful feature of dual-comb systems is that they can be used in free-running mode; that is, no phase locking is required, and any variations of comb spacing and $f _ { \mathrm { c e o } }$ frequency can be detected with continuous-wave transfer lasers and subsequently compensated by software algorithms76.

## Fibre XUV sources

Carrier phase control of ultrafast pulses has been essential for the development of attosecond pulse sources and precision XUV spectroscopy, both of which rely on high-harmonic generation induced by high peak power pulses (focused intensity \~1013 W cm−2). Such high intensities can be realized either by using optical parametric amplifiers pumped by fibre lasers or by field enhancement of a high-power fibre laser in an external cavity48. Enhancement cavities enable the generation of XUV pulses at the full repetition rate of comb oscillators and are thus suitable for XUV comb spectroscopy. XUV fibre sources are still far from being commercially viable, but they are invaluable in advancing many areas of science and are therefore discussed here.

An experimental configuration for the generation of an XUV comb is shown in Fig. 477. This set-up employs an Yb fibre pump system that employs CPA and delivers 90-fs pulses at a 150-MHz repetition rate with an average output power of 80  W (ref.  53). To achieve cavity enhancement, the laser comb lines need to be matched to the resonances of the high-finesse cavity; this is accomplished using a Pound–Drever–Hall locking scheme. A very low cavity dispersion is critical for realizing broad overlap between the laser combs and the cavity modes. Because all cavity mirrors have some residual dispersion, the minimum achievable intracavity pulse widths are limited to around 30–50  fs, with possible intracavity power enhancements in the range 100–1,000. An average intracavity power of 8 kW and an intracavity peak intensity of ${ \sim } 8 \times 1 0 ^ { 1 3 } \mathrm { W } \mathrm { c m } ^ { - 2 }$ have been achieved; both parameters were limited by plasma-related peak power clamping in the cavity78. By using an intracavity high-groove-density vacuum-ultraviolet grating for output coupling, an average power of 10–20 μW was obtained in the spectral range 50–100 nm, the high-harmonic-generation output power in this spectral range is within an order of magnitude of the undulator output of the Berkeley Advanced Light Source77. A shortcoming of a vacuum-ultraviolet grating is the reduced output coupling eficiency at short wavelengths. This limitation can be overcome by using a pierced mirror for output coupling. By adopting this strategy and using short pulses obtained by applying external pulse compression to the output of an Yb fibre system, an output wavelength as short as 11 nm has been achieved78. Yb-fibre systems have been demonstrated that produce 25-fs pulses at an average output power of 250 W (ref. 79). Further improvements on the extremeultraviolet side of the output spectrum are anticipated as the use of shorter pulses is expected to permit higher peak intensities to be generated in enhancement cavities. An alternative approach is to use high-harmonic generation in conjunction with high-power, Tm-based fibre combs. This is also expected to produce usable extreme-ultraviolet output below the water window near 4 nm, enabling interesting applications in biological imaging.

Although high-harmonic generation from enhancement cavities is useful for XUV comb spectroscopy applications, attosecond science often requires the generation of isolated attosecond pulses. This generally necessitates using few-cycle pump pulses in conjunction with high laser intensities (\~1014  W  cm−2), which cannot be directly accessed by fibre lasers because of the limited bandwidths of fibre amplifiers (around 7–14 THz). To reduce the pulse widths of fibre laser systems, external compression in solidcore and hollow-core waveguides has been implemented. External compression in solid-core waveguides has been used to produce high-quality, 25-fs pulses with pulse energies of a few microjoules (ref. 79), but further energy scaling may be dificult because of the self-focusing limit of optical fibres. Pulse compression in hollowcore fibres has produced a significantly higher pulse energy of 93 μJ, although the compressed pulse width was only 81 fs and the pulse quality was limited80.

Probably the most attractive method for generating pulses from fibre systems beyond the fibre bandwidth and self-focusing limits is based on optical-parametric CPA. One promising approach is to add solid-state pump stages to realize optical-parametric CPA with fibre sources81. This early work used electronic synchronization between the solid-state pump laser and a 1.55-μm fibre signal source. The availability of fibre and bulk supercontinuum sources and optical parametric generators in PPLN means that all-optical synchronization schemes can now be implemented82. Alternative approaches are to use an all-fibre system83 or a fibre pump in conjunction with a solid state oscillator84. An all-fibre system has been used in a non-collinear optical-parametric-amplifier configuration to generate femtosecond pulses that were tunable over the wavelength range 300–1,000 nm, although their energies were too low for XUV generation83. Much higher pulse energies can be obtained using optical-parametric CPA. A 200-W fibre CPA pump laser that produced 200-μJ, 470-fs pump pulses has recently been used to generate 14-μJ, 2.1-cycle pulses at a repetition rate of 600 kHz; these pulses are expected to be able to yield isolated attosecond pulses via high-harmonic generation85. Although these results are very impressive, state-of-the-art solid-state pump lasers can produce 100 times higher pulse energies and consequently 100 times higher parametric amplifier outputs, albeit at a repetition rate of only 10 kHz (ref. 86). Fibre-based XUV sources for isolated attosecond pulse generation thus need further improvements before they can compete with solid-state-laser architectures. For now, the use of combinations of ultrafast fibre and solid-state-laser systems may ofer more flexibility for attosecond science82.

## Future directions

Fibre-laser-pumped parametric amplifiers are just one of many avenues that are currently being investigated with a view to exceeding the limited peak power (\~10 GW) of fibre systems. All these solutions typically involve adding a high level of complexity to the system architecture. The most popular method for power scaling has been coherent addition or beam combination. In conventional coherent addition, a pulse is split spatially and amplified in an ensemble of individual independent amplifiers, before being spatially recombined. These amplifiers need to be further designed to eliminate any group delay between the individual amplifier sections. In addition, the optical path delay between individual amplifiers needs to be controlled to within a fraction of a wavelength using appropriate feedback electronics. Spatial beam combination also allows for amplification of individual spectral components along diferent amplifiers before spatial and spectral recombination; this has the additional benefit of combating gain narrowing in the amplifiers. A system with two coherently combined fibre rods holds the current record of \~3  mJ for the highest pulse energies generated from an ultrafast fibre laser87. As set-ups for spatial beam combination greatly increase the component count and the cost of ultrafast fibre-laser systems, other beam combination architectures (for example, those based on multicore fibres) have also been investigated88. However, the performance achieved to date89 is orders of magnitude below that realized using independent amplifiers. Another alternative for power scaling is divided pulse amplification90 in which a pulse train is split into several replicas along two polarization axes in the time domain, amplified and then coherently stitched back together with the help of a polarization flip (for example, by using a Faraday rotator mirror). When divided pulse amplification is applied to saturated amplifiers, increased amplifier saturation and diferent amplifier-induced phase variations between the pulse replicas become problematic, and only a factor of three increase in pulse energy has so far been demonstrated with high-energy pulses91.

## Summary and conclusions

Ultrafast fibre lasers are now a mainstay of the laser industry, and they are continuing to serve as a springboard for launching into new scientific horizons. It would be impossible to list all of the many fortuitous factors that have contributed to this tremendous development. On the industrial side, the ‘telecom bubble’, which took the photonics industry by surprise, has greatly contributed to cost reduction and improvements to fibre components and pump diodes. On the research side, the invention of fibre Bragg gratings, photonic-crystal fibres, large-mode-area fibres, fibre supercontinuum sources and frequency combs has played a very significant role in the process. At the most basic level, ultrafast fibre systems have become a commodity market, which will spur further continued rapid deployment in industrial and medical environments. The challenge will be to foresee future technological advances that will enable further growth. The exploitation of nonlinear efects in gas-filled fibres92 has already produced many new applications, which have not been discussed here. Alternatively, coherent beam combination may be an area that could greatly expand the capabilities of fibre technology, as recently suggested in the ICAN proposed target of a 10-J, 10-kHz ultrafast fibre system93. Certainly, the recent development of frequency combs and progress in precision spectroscopy have greatly contributed to the general availability of phase-control electronics. Once phase-control electronics become as commonplace as power supplies, the complexity of beam combination may become quite manageable, enabling it to be used in commercial applications. In the near term, however, it will probably be the hard work of engineers striving to reduce costs and develop numerous unheralded industrial applications that will be critical for combining progress in the academic and industrial spheres.

Received 17 July 2013; accepted 13 September 2013; published online 20 October 2013; corrected online 28 October 2013

## References

1. Hopkins, H. H. & Kapany, N. S. A flexible fibrescope, using static scanning. Nature 173, 39–41 (1954).

2. Kao, C. K. Nobel Lecture: sand from centuries past: send future voices fast. Rev. Mod. Phys. 82, 2299–2303 (2010).

3. Snitzer, E. Optical maser action of Nd+3 in a barium crown glass. Phys. Rev. Lett. 7, 444–446 (1961).

4. Mears, R., Reekie, L., Jauncey, I. M. & Payne, D. N. Low-noise erbium-doped fibre amplifier operating at 1.54μm. Electron. Lett. 23, 1026–1028 (1987).

5. Desurvire, E., Simpson, J. R. & Becker, P. C. High-gain erbium-doped traveling wave fiber amplifier. Opt. Lett. 12, 888–890 (1987).

6. Fermann, M., Hofer, M., Haberl, F. & Craig-Ryan, S. P. Femtosecond fibre laser. Electron. Lett. 26, 1737–1738 (1990).

7. Duling, I. N. III All-fiber ring soliton laser mode locked with a nonlinear mirror. Opt. Lett. 16, 539–541 (1991).

8. Tamura, K., Ippen, E. P., Haus, H. A. & Nelson, L. E. 77-fs pulse generation from a stretched-pulse mode-locked all-fiber ring laser. Opt. Lett. 18, 1080–1082 (1993).

9. Hartl, I., Imeshev, G., Dong, L., Cho, G. C. & Fermann, M. E. Ultra-compact dispersion compensated femtosecond fiber oscillators and amplifiers. Paper CThG1 in Conf. on Lasers Electro-Optics (OSA, 2005).

10. Baumann, E. et al. High-performance, vibration-immune, fiber-laser frequency comb. Opt. Lett. 34, 638–640 (2009).

11. Aguergaray, C., Broderick, N. G. R., Erkintalo, M., Chen, J. S. Y. & Kruglov, V. Mode-locked femtosecond all-normal all-PM Yb-doped fiber laser using a nonlinear amplifying loop mirror. Opt. Express 20, 10545–10551 (2012).

12. Fermann, M. E., Haberl, F., Hofer, M. & Hochreiter, H. Nonlinear amplifying loop mirror. Opt. Lett. 15, 752–754 (1990).

13. König, J., Nolte, S. & Tünnermann, A. Plasma evolution during metal ablation with ultrashort laser pulses. Opt. Express 13, 10597–10607 (2005).

14. Stock, M. L., Galvanauskas, A., Fermann, M. E., Mourou, G. & Harter, D. Generation of high-power femtosecond optical pulses by chirped pulse amplification in erbium doped fibers. in Proc. Opt. Soc. Am. Top. Meeting on Nonlinear Guided Wave Phenomena (OSA, 1993).

15. Galvanauskas, A., Blixt, P. & Tellefsen, J. A. Generation of femtosecond optica pulses with nanojoule energy from a diode laser and fiber based system. Appl. Phys. Lett. 63, 1742 (1993).

16. Ilbey, E. et al. Nonlinear chirped-pulse amplification of a soliton-similariton laser to \~1 μJ at 1550 nm. Paper CTu2M in CLEO: Science and Innovations (OSA, 2012).

17. Juhasz, T., Kastis, G. A., Suárez, C., Bor, Z. & Bron, W. E. Time-resolved observations of shock waves and cavitation bubbles generated by femtosecond laser pulses in corneal tissue and water. Las. Surg. Med. 19, 23–31 (1996).

18. Chichkov, B., Momma, C., Nolte, S., von Alvensleben, F. & Tünnermann, A. Femtosecond, picosecond and nanosecond laser ablation of solids. Appl. Phys. A 63, 109–115 (1996).

19. Le Drogof, B. et al. Laser-ablated volume and depth as a function of pulse duration in aluminum targets. Appl. Opt. 44, 278–281 (2005).

20. Hu, W., Shin, Y. C. & King, G. Modeling of multi-burst mode pico-second laser ablation for improved material removal rate. Appl. Phys. A 98, 407–415 (2010).

21. Limpert, J. et al. High-power picosecond fiber amplifier based on nonlinear spectral compression. Opt. Lett. 30, 714–716 (2005).

22. Fermann, M. E. Single-mode excitation of multimode fibers with ultrashor pulses. Opt. Lett. 23, 52–54 (1998).

23. Koplow, J. P., Kliner, D. A. V. & Goldberg, L. Single-mode operation of a coiled multimode fiber amplifier, Opt. Lett. 25, 442–444 (2000).

24. Ma, X., Liu, C.-H., Chang, G. & Galvanauskas, A. Angular-momentum coupled optical waves in chirally-coupled-core fibers. Opt. Express 19, 26515–26528 (2011).

25. Wong, W. S., Peng, X., McLaughlin, J. M. & Dong, L. Breaking the limit of maximum efective area for robust single-mode propagation in optical fibers. Opt. Lett. 30, 2855–2857 (2005).

26. Stutzki, F. et al. High average power large-pitch fiber amplifier with robust single-mode operation. Opt. Lett. 36, 689–691 (2011).

27. Birks, T. A., Knight, J. C. & Russell, P. St. J. Endlessly single-mode photonic crystal fiber. Opt. Lett. 22, 961–963 (1997).

28. Jansen, F. et al. The influence of index-depressions in core-pumped Yb-doped large pitch fibers. Opt. Express 18, 26834–26842 (2010).

29. Alkeskjold, T. T., Laurila, M., Scolari, L. & Broeng, J. Single-mode ytterbiumdoped large-mode-area photonic bandgap rod fiber amplifier. Opt. Express 19, 7398–7409 (2011).

30. Gu, G. et al. Impact of fiber outer boundaries on leaky mode losses in leakage channel fibers. Opt. Express 21, 24039–24048 (2013).

31. Dong, L. et al. Ytterbium-doped all glass leakage channel fibers with highly fluorine-doped silica pump cladding. Opt. Express 17, 8962–8969 (2009).

32. Fu, L., McKay, H. A. & Dong, L. Extremely large mode area optical fibers formed by thermal stress. Opt. Express 17, 11782–11793 (2009).

33. Nicholson, J. W. et al. Nanosecond pulse amplification in a 6000 μm2 efective area higher-order mode erbium-doped fiber amplifier. Paper JTh1l.2 in Quant Electron. Las. Sci. Conf. (OSA, 2012).

34. Stutzki, F. et al. 26 mJ, 130 W Q-switched fiber-laser system with neardifraction-limited beam quality. Opt. Lett. 37, 1073–1075 (2012).

35. Eidam, T. et al. Fiber chirped-pulse amplification system emitting 3.8 GW peak power. Opt. Express 19, 255–260 (2011).

36. Ranka, J. K., Windeler, R. S. & Stentz, A. J. Visible continuum generation in air silica microstructure optical fibers with anomalous dispersion at 800 nm. Opt. Lett. 25, 25–27 (2000).

37. Dudley, J. M., Genty, G. & Coen, S. Supercontinuum generation in photonic crystal fiber. Rev. Mod. Phys. 78, 1135–1184 (2006).

38. Pedersen, M. O. et al. High power polarization maintaining supercontinuum source. Paper p1-1 in Las. Electro-Opt. 2007 Inter Quant. Electron. Conf. (2007).

39. Onishi, M. et al. Highly nonlinear dispersion-shifted fibers and their application to broadband wavelength converter. Opt. Fib. Technol. 4, 204–214 (1998).

40. Travers, J. C. Blue extension of optical fibre supercontinuum generation. J. Opt. 12, 113001 (2010).

41. Price, J. H. et al. Mid-IR supercontinuum generation from nonsilica microstructured optical fibers. IEEE J. ofSel. Top. Quant. Electron. 13, 738–749 (2007).

42. Gorbach, A. V. & Skryabin, D. V. Light trapping in gravity-like potentials and expansion of supercontinuum spectra in photonic-crystal fibres. Nature Photon. 1, 653–657 (2007).

43. Hall, J. L. Nobel Lecture: Defining and measuring optical frequencies. Rev. Mod. Phys. 78, 1279–1295 (2006).

44. Udem, T., Reichert, J., Holzwarth, R. & Hänsch T.  W. Absolute optica frequency measurement of the cesium D line with a mode-locked laser. Phys. Rev. Lett. 82, 3568–3571 (1999).

45. Schibli, T. R. et al. Optical frequency comb with submillihertz linewidth and more than 10 W average power. Nature Photon. 2, 355–359 (2008).

46. Lee, C.-C. et al. Frequency comb stabilization with bandwidth beyond the limit of gain lifetime by an intracavity graphene electro-optic modulator. Opt. Lett. 37, 3084–3086 (2012).

47. Washburn, B. R. et al. Phase-locked, erbium-fiber-laser-based frequency comb in the near infrared. Opt. Lett. 29, 250–252 (2004).

48. Hartl, I. et al. Cavity-enhanced similariton Yb-fiber laser frequency comb: 3 × 1014 W/cm2 peak intensity at 136 MHz. Opt. Lett. 32, 2870–2872 (2007).

49. Bethge, J., Jiang, J., Mohr, C., Fermann, M. & Hartl, I. Optically referenced Tm-fiber-laser frequency comb. Paper AT5A.3 in Adv. Solid-State Photon. (OSA, 2012).

50. Kumkar, S. et al. Femtosecond coherent seeding of a broadband Tm:fiber amplifier by an Er:fiber system. Opt. Lett. 37, 554–556 (2012).

51. Krauss, G. et al. All-passive phase locking of a compact Er:fiber laser system. Opt. Lett. 36, 540–542 (2011).

52. Granzow, N. et al. Mid-infrared supercontinuum generation in As S -silica “nano-spike” step-index waveguide. Opt. Express 21, 10969–10977 (2013).

53. Ruehl, A., Marcinkevicius, A., Fermann, M. E. & Hartl, I. 80 W, 120 fs Yb-fiber frequency comb. Opt. Lett. 35, 3015–3017 (2010).

54. Wilken, T. et al. A frequency comb and precision spectroscopy experiment in space. Paper AF2H.5 in CLEO: Appl. Technol. (OSA, 2013).

55. Zimmermann, M., Gohle, C., Holzwarth, R., Udem, T. & Hnsch T. W. Optical clockwork with an ofset-free diference-frequency comb: accuracy of sum-and diference-frequency generation. Opt. Lett. 29, 310–312 (2004).

56. Gambetta, A. et al. Milliwatt-level frequency combs in the 8-14 μm range via diference frequency generation from an Er: fiber oscillator. Opt. Lett. 38, 1155–1157 (2013).

57. Adler, F. et al. Phase-stabilized, 1.5 W frequency comb at 2.8–4.8 μm. Opt. Lett. 34, 1330–1332 (2009).

58. Wong, S. T. et al. Self-phase-locked degenerate femtosecond optical parametric oscillator. Opt. Lett. 33, 1896–1898 (2008).

59. Leindecker, N. et al. Octave-spanning ultrafast OPO with 2.6–6.1μm instantaneous bandwidth pumped by femtosecond Tm-fiber laser. Opt. Express 20, 7046–7053 (2012).

60. Phillips, C. R. et al. Widely tunable midinfrared diference frequency generation in orientation-patterned GaAs pumped with a femtosecond Tmfiber system. Opt. Lett. 37, 2928–2930 (2012).

61. Diddams, S. A. The evolving optical frequency comb. J. Opt. Soc. Am. B 27, B51–B62 (2010).

62. Newbury, N. R. Searching for applications with a fine-tooth comb. Nature Photon. 5, 186–188 (2011).

63. Maddaloni, P., Cancio, P. & De Natale, P. Topical review: optical comb generators for laser frequency measurement. Meas. Sci. Technol. 20, 2001–2012 (2009).

64. Gatti, D. et al. High-precision molecular interrogation by direct referencing of a quantum-cascade-laser to a near-infrared frequency comb. Opt. Express 19, 17520–17527 (2011).

65. Telle, H. R., Lipphardt, B. & Stenger, J. Kerr-lens, mode-locked lasers as transfer oscillators for optical frequency measurements. Appl. Phys. B 74, 1–6 (2002).

66. Galli, I. et al. Molecular gas sensing below parts per trillion: radiocarbondioxide optical detection. Phys. Rev. Lett. 107, 270802 (2011).

67. Langridge, J. M. et al. Cavity enhanced absorption spectroscopy of multiple trace gas species using a supercontinuum radiation source. Opt. Express 16, 10178–10188 (2008).

68. Haakestad, M. W. et al. Broadband intracavity molecular spectroscopy with a degenerate mid-IR OPO. Paper CF2C.2 in CLEO: Sci. Innov. (2012).

69. Foltynowicz, A. et al. Optical frequency comb spectroscopy. Faraday Discuss. 150, 23–31 (2011).

70. Thorpe, M. J. & Ye, J. Cavity-enhanced direct frequency comb spectroscopy. Appl. Phys. B 91, 397–414 (2008).

71. Méjean, G. et al. A transportable spectrometer for in situ and local measurements of iodine monoxide at mixing ratios in the 10−14 range. Appl. Phys. Lett. 100, 251110 (2012).

72. Thorpe, M. J., Balslev-Clausen, D., Kirchner, M. S. & Ye, J. Cavity-enhanced optical frequency comb spectroscopy: application to human breath analysis. Opt. Express 16, 2387–2397 (2008).

73. Diddams, S. A., Hollberg, L. & Mbele, V. Molecular fingerprinting with the resolved modes of a femtosecond laser frequency comb. Nature 445, 627–630 (2007).

74. Godbout, M., Deschênes, J.-D. & Genest, J. Spectrally resolved laser ranging with frequency combs. Opt. Express 18, 15981–15989 (2010).

75. Coddington, I., Swann, W. C. & Newbury, N. R. Coherent multiheterodyne spectroscopy using stabilized optical frequency combs. Phys. Rev. Lett. 100, 13902 (2008).

76. Giaccari, P., Deschênes, J.-D., Saucier, P., Genest, J. & Tremblay, P. Active Fourier-transform spectroscopy combining the direct RF beating of two fiber based mode-locked lasers with a novel referencing method. Opt. Express 16, 4347–4365 (2008).

77. Yost, D. C. et al. Power optimization of XUV frequency combs for spectroscopy applications. Opt. Express 19, 23483–23493 (2011).

78. Pupeza, I. et al. Compact high-repetition-rate source of coherent 100 eV radiation. Nature Photon. 7, 608–612 (2013).

79. Jocher, C., Eidam, T., Stefen, H., Limpert, J., Tünnermann, A. 23 fs pulses at 250 W of average power from a FCPA with solid core nonlinear compression. Paper 86011F in SPIE LASE (OSA, 2013).

80. Hädrich, S. et al. 100 W nonlinear compression in hollow core fibers at 1 MHz repetition rate. Paper AT1A.6 in Adv. Solid-State Photon. (OSA, 2012).

81. Galvanauskas, A., Hariharan, A., Harter, D., Arbore, M. A. & Fejer, M. M. High-energy femtosecond pulse amlification in a quasi-phase-matched parametric amplifier. Opt. Lett. 23, 210–212 (1998).

82. Biegert, J., Bates, P. K. & Chalus, O. New mid-infrared light sources. IEEE J. Select. Top. Quant. Electron. 18, 31–540 (2012).

83. Schriever, C., Lochbrunner, S., Krok, P. & Riedle, E. Tunable pulses from below 300 to 970 nm with durations down to 14 fs based on a 2 MHz ytterbiumdoped fiber system. Opt. Lett. 33, 192–194 (2008).

84. Limpert, J. et al. Ultrafast fiber lasers for strong-field physics experiments. Las. Photon. Rev. 5, 634–646 (2011).

85. Krebs, M. et al. Towards isolated attosecond pulses at megahertz repetition rates. Nature Photon. 7, 555–559 (2013).

86. Schulz, M. et al. Yb: YAG Innoslab amplifier: eficient high repetition rate subpicosecond pumping system for optical parametric chirped pulse amplification. Opt. Lett. 36, 2456–2458 (2011).

87. Klenke, A. et al. Coherently-combined two channel femtosecond fiber CPA system producing 3 mJ pulse energy. Opt. Express 19, 24280–24285 (2011).

88. Hartl, I. et al. Multi-core leakage-channel fiber for coherent beam combining. Paper 7195–59 in Photonics West (SPIE, 2009).

89. Paurisse, M., Hanna, M., Druon, F. & Georges, P. Wavefront control of a multicore ytterbium-doped pulse fiber amplifier by digital holography. Opt. Lett. 35, 1428–1430 (2010).

90. Zhou, S., Wise, F. W. & Ouzounov, D. G. Divided-pulse amplification of ultrashort pulses. Opt. Lett. 32, 871–873 (2007).

91. Zaouter, Y. et al. Femtosecond fiber chirped- and divided-pulse amplification system. Opt. Lett. 38, 106–108 (2013).

92. Couny, F. & Benabid, F. Optical frequency comb generation in gas-filled hollow core photonic crystal fibres. J. Opt. A 11, 103002 (2009).

93. Mourou, G., Brocklesby, B., Tajima, T. & Limpert, J. The future is fibre accelerators. Nature Photon. 7, 258–261 (2013).

## Additional information

Reprints and permissions information is available online at www.nature.com/reprints. Correspondence and requests for materials should be addressed to M.E.F.

## Competing financial interests

M.E.F. is employed by IMRA, a commercial manufacturer of ultrafast fibre lasers.

## Ultrafast fibre lasers

Martin E. Fermann & Ingmar Hartl

Nature Photon. 7, 868–874 (2013); published online 20 October 2013; corrected after print 28 October 2013.

In the version of this Review Article originally published online and in print, the label for the horizontal axis in Fig. 3 should read “Wavelength (μm)” and not “Wavelength (nm)”. This has now been corrected in both the HTML and PDF versions of the Review Article.

## ERRATUM

## Ultrafast fibre lasers

Martin E. Fermann & Ingmar Hartl

Nature Photon. 7, 868–874 (2013); published online 20 October 2013; corrected after print 28 October 2013.

In the version of this Review Article originally published online and in print, the DOI was incorrectly specified as 10.1038/nphoton.2013.270. The correct DOI is 10.1038/nphoton.2013.280. This has now been corrected in both the HTML and PDF versions of the Review Article.