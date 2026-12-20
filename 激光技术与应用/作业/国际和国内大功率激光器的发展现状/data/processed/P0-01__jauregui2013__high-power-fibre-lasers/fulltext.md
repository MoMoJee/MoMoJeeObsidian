# High-power fibre lasers

Cesar Jauregui1\*, Jens Limpert1,2,3 and Andreas Tünnermann1,2,3

Fibre lasers are now associated with high average powers and very high beam qualities. Both these characteristics are required by many industrial, defence and scientific applications, which explains why fibre lasers have become one of the most popular laser technologies. However, this success, which is largely founded on the outstanding characteristics of fibres as an active medium, has only been achieved through researchers around the world striving to overcome many of the limitations imposed by the fibre architecture. This Review focuses on these limitations, both past and current, and the creative solutions that have been proposed for overcoming them. These solutions have enabled fibre lasers to generate the highest difraction-limited average power achieved to date by solid-state lasers.

ibre lasers have gained a solid reputation as being power-scalable solid-state lasers capable of delivering an extremely high beam quality. This reputation is widely acknowledged now, but it was not always clear that this would be the case. In fact, optical fibres were initially developed for telecommunications1 with a view to realizing low-attenuation, high-capacity channels as a substitute for conventional cables. Consequently, in the early years, most research focused on perfecting fibres as telecommunication channels2,3. In those years, only a few visionaries were thinking about using fibres outside of the communication field4. However, the excellent properties of fibres as active media for lasers, particularly their excellent beam quality provided by the waveguide structure, were soon recognized5. Subsequently, researchers around the world started to improve the technology, until, in 1985, the first low-loss Nd-doped fibre was fabricated6 and its operation as a laser was demonstrated7. These results sparked a revolution in the telecommunication industry, as they enabled all-optical long-haul communication systems, thus fully unlocking the potential of fibre optics for communications.

The evolution of high-power fibre lasers, however, only really took of in 1988, after the demonstration of the concept of double cladding8, an idea first proposed in 19749. Subsequently, as illustrated in Fig.  1, the average output power of continuous-wave, nearly difraction-limited fibre lasers has been increasing exponentially for about two decades: the average power evolved from just a few watts10 in the early 1990s to more than 100 W at the beginning of the new century11, and it then broke the 1-kW barrier in 200212, reaching \~10 kW in 200913. Ultrashort-pulse fibre lasers have been developed at a similar rate, attaining average powers of more than 100 W by 200514 and almost 1 kW by 200915.

This unprecedented increase in the average power of fibre lasers can give the misleading impression that the development path has been easy. Although this progress is partially attributable to the outstanding characteristics of fibres as an active medium, a substantia part of it is a direct consequence of the eforts of many researchers around the world to overcome the limitations imposed by the fibre architecture. This Review recognizes the contribution of all those men and women whose creativity and ideas have enabled fibre lasers to deliver the highest difraction-limited average power of solid-state lasers to date.

## Classic limitations and solutions

Most of the advantages of fibre lasers stem from the fibre geometry. A waveguide structure that is able to guide light in a stable manner over very long distances enables very large single-pas gains to be realized as a result of the long interaction path of light with the active medium. Such high gains are advantageous for not only amplifiers, they also substantially facilitate laser operation and enable the realization of very simple resonators. Moreover, singlemode light propagation results in a very high beam quality that i largely independent of the output power. Furthermore, the abilities to inscribe narrowband reflectors (known as fibre Bragg gratings) directly inside a fibre16 and to combine or split light beams in a single fibre have led to alignment-free laser systems — a unique devel opment among high-power lasers — and they have contributed to the rapid adoption of this technology. Finally, the large surface-toactive-volume ratio of active fibres means that heat can be easily extracted, enabling active fibres to be operated at very high average powers. These power-handling capabilities are further enhanced by the use of eficient rare-earth dopants, such as ytterbium17, which allows operation with pump wavelengths very close to the signal wavelength.

![](images/462b2fe4dcde9f6eec3697e7d1dbe0dc146dd7a49c5d00345db49115e961e4cf.jpg)  
Figure 1 | Evolution of the average output power of nearly difraction limited fibre lasers (emitting either a continuous wave or ultrashort pulses) over the past 25 years. Note that the exponential increase in the average output power stopped around 2010 as the result of encountering a new limitation — mode instabilities. Subsequently, a 20-kW continuous wave commercial fibre laser was announced in 2013 (green diamond), but its beam quality has yet to be precisely specified.

In spite of these advantages, the small diameter of the fibre core (\~10  μm in single-mode fibres) and the small acceptance angle limited the ability of active fibres to accept pump light in the early years. This is because a high beam quality (that is, the beam can be focused to a small spot and has a relatively low divergence) is required to eficiently couple a beam to a fibre core. However, in the 1980s, high-power, high-beam-quality pump diodes were not available. In fact, even today, it can be dificult to find a high-brightness pump source that delivers more than a few watts. The inability to couple high pump powers in early fibres resulted in these devices being regarded as laboratory curiosities. This perception started to change in 1988 with the first experimental demonstration of double cladding8, a concept that was first proposed in 19749. This concept involves cladding the active fibre with a lower refractive index material (a polymer, glass or, more recently, air) so that the inner cladding (pump core in Fig. 2) can guide light. The large diameters of the inner claddings used for active fibres (hundreds of micrometres) combined with the relatively large index diference between the inner and outer claddings make the inner cladding ideal for coupling the low-beam-quality light emitted by high-power diodes (Fig. 2). Therefore, the development of double-clad fibres overcame the first big limitation of fibre technology by providing the means to couple high-power pump light into active fibres eficiently. This enabled the spectacular development in the average output power depicted in Fig. 1.

The fibre lasers with the highest average powers today use a further refinement of this technology, known as tandem pumping18. Here, the output of several double-clad fibre lasers is combined into a single high-brightness beam to pump the main amplifier fibre. Using this strategy, it is possible to pump closer to the emission wavelength, thus reducing the quantum defect heating. Additionally, the high brightness of this pump source can also allow the length of the main amplifier fibre to be reduced, therefore helping to mitigate one of the main limitations of fibre lasers systems — nonlinear efects.

Even though most of the advantages of this solid-state laser technology stem from the fibre geometry, this geometry is also the source of its main limitation. Specifically, the long path lengths of the tightly confined light in the fibre core ofer the perfect conditions for inducing nonlinear efects, even at modest powers. Various nonlinear efects can occur in optical fibres19, but those that most degrade the performance of fibre lasers are stimulated Brillouin scattering (SBS, which usually dominates with narrowband signals), stimulated Raman scattering (SRS, which usually dominates with broadband signals), self-phase modulation (which is important for short and ultrashort pulses) and self-focusing (which sets the ultimate power limit).

SBS20 is a nonlinear efect that arises from the interaction of light with acoustic waves propagating in the fibre. It is characterized by a sharp power threshold above which energy starts being transferred from the signal to a frequency-downshifted (by \~11 GHz in silica) beam propagating in the opposite direction to the signal. SBS causes two main problems in fibre lasers: it caps the power (either peak or average) that can be transmitted through the system and the counter-propagating scattered beam can easily destabilize amplifiers and oscillators, creating giant pulses that usually cause physical damage to the fibre21. Interestingly, the SBS gain becomes inversely proportional to the bandwidth of the laser signal above \~10 MHz. Therefore, a typical approach used to mitigate SBS is to modulate the light with a pseudo-random signal in order to broaden its spectrum. The use of this technique in combination with the natural broadening of the Brillouin gain that occurs as a result of the longitudinal temperature gradient in active fibres has enabled output average powers of over 1 kW to be realized in single-frequency fibre lasers22. Another way to mitigate SBS is to employ fibres that reduce the overlap between the light and the acoustic modes by providing an acoustically anti-guiding profile23. Using this approach, the Brillouin threshold has been increased by up to a factor ten24.

![](images/427005e0d223e0b7e319b9dfbcaa6f53213c78776f11bb2edd1342b4723d6b31.jpg)  
Figure 2 | Schematic of a high-power, double-clad fibre amplifier. The signal is coupled in the fibre core, which contains the active material, whereas the pump is coupled in the fibre cladding. This structure allows the pump to be progressively absorbed by the active material in the core as the pump propagates along the fibre. This absorbed pumped energy is used to amplify the signal.

SRS25 arises from the interaction of light with vibrations of the glass lattice. Like SBS, it exhibits a sharp power threshold (much higher than that of SBS) at which the light is scattered in a fre quency-downshifted beam. Additionally, SRS limits the maximum power that can be extracted from a fibre laser. However, unlike SBS, SRS acts on broadband signals and the scattered light can propagate in the backward or forward direction. Furthermore, SRS can start from spontaneous Raman scattering (that is, light spontaneously scattered by lattice vibrations) or it can be seeded by the ampli fied spontaneous emission generated in active fibres26. Today, SRS is typically the most limiting nonlinear efect in continuous-wave, high-power fibre lasers. As the frequency shift associated with SRS is \~13  THz in silica, spectral filtering techniques can be used to mitigate it. Over the years, several mitigation strategies have been developed and successfully tested; these include the inscription of long-period gratings designed to attenuate the scattered beam27 and the use of special fibres that prohibit the propagation of radiation with the frequency of the scattered beam in their cores28,29. These techniques typically increase the Raman threshold by a factor two.

When high-intensity light propagates through the core of a fibre, its refractive index is modified in a quasi-instantaneous, nonlinear way. This nonlinear dependence of the refractive index of a material on the intensity of light is produced by the Kerr efect19, which modifies the phase of a light wave through the nonlinear variation of the optical path. This does not present much of a problem for continuous-wave operation, because this phase change is constant in time. In contrast, for pulsed operation, the Kerr efect produces an instantaneous phase shift that varies across the duration of the pulse. This manifestation of the Kerr efect in the time domain is known as self-phase modulation30. Although its impact is not as dramatic as those of SRS or SBS, it still limits pulsed operation in chirped pulse amplification systems (see below) by reducing the eficiency of the recompression process. State-of-the-art, high power, high-energy, ultrafast fibre lasers include a phase modulator before the main amplification stages to pre-compensate for phase distortions created by self-phase modulation in active fibres31.

The above-described nonlinear efects give rise to severe limitations in diferent operation regimes, but the ultimate limit is always determined by self-focusing. This is an extreme manifestation of the Kerr efect in the space domain that produces a nonlinear focusing lens in the fibre core. If the focusing power of this lens is high enough, the light beam will collapse, concentrating all the energy in a tiny spot and causing irreversible material damage in the fibre32. Unlike other nonlinear efects, the self-focusing limit is depend ent only on the peak power of the beam; it does not depend on the peak intensity. This limit is \~4 MW for linearly polarized light and \~6 MW for circularly polarized light33 at wavelengths around 1 μm. As mentioned above, self-focusing represents the ultimate limit for the peak power that can be reached at any point along a fibre laser, and no solution has yet been found for it. One way to extend this limit to significantly higher powers is to change the operation wavelength, which is possible because active fibres can amplify light from the visible to the mid-infrared region34, depending on the dopant. For example, thulium-doped fibre lasers operating around 2  μm have a clear advantage over conventional ytterbium-doped systems operating around 1 μm because the self-focusing limit varies quadratically with the wavelength35; consequently, at 2 μm, the selffocusing limit will be \~16 MW for linear polarization and \~24 MW for circular polarization.

![](images/26a3fd59613288286a47f1fef8b197da05ab842d1ae6493407beb4da55459ce0.jpg)  
Figure 3 | Evolution of pulse energy versus average output power of single-emitter femtosecond fibre lasers since 2002. This figure shows that two well-defined types of systems have been developed: those delivering high average powers but low pulse energies (blue), and those delivering high pulse energies but low average powers (red). When attempting to develop systems capable of emitting high pulse energies at high average powers (in the direction indicated by the red arrow), a limit was encountered (black dashed line) because of mode instabilities.

With the exception of self-focusing, all the above-described nonlinear efects become more pronounced with an increase in the product of the peak intensity and the fibre length. Therefore, a general way of simultaneously mitigating most nonlinear efects is to reduce the intensity of the light in the fibre core. This can be achieved by increasing the core diameter, and hence the mode field diameter. This method provides a two-fold advantage: it reduces the intensity and it enables shorter fibres to be used (as a larger core increases the pump absorption for fixed cladding dimensions), thus further reducing the impact of nonlinear efects. However, increasing the core size typically results in multimode light propagation, which can reduce the beam quality of an active fibre. To preserve strictly single-mode propagation in these large-mode-area fibres, it is essential to reduce the index diference between the core and the cladding (and hence the numerical aperture of the fibre) with increasing core diameter. However, the minimum numerical aperture achievable using present manufacturing techniques is \~0.05, which limits the maximum core diameter for strictly single-mode operation to \~16 μm (ref. 34). Therefore, a stepindex, large-mode-area fibre with a larger diameter will essentially be a multimode waveguide. However, using an arrangement of holes around a solid area of the fibre that forms the core (that is, a photonic crystal fibre), and adjusting the hole size and spacing, can result in fibres with very low efective numerical apertures. This enables the fibre core size to be increased, while preserving efective single-mode operation36. Using this technology, fibres with core diameters as large as 100 μm have been realized37. Unfortunately, such large modes are very sensitive to bending and consequently fibres with cores larger than 50 μm generally have to be kept straight. This approach thus sacrifices the flexibility of fibres and the ability to build all-fibre spliced systems, in order to fully unleash the potential of fibre lasers. Some fibre designs have been produced that seek to obtain large mode areas without relinquishing the flexibility of optical fibres or their ability to be spliced38,39, but the performance of these promising designs is still a step behind that achieved with straight fibres.

Another way to increase the core size is by incorporating mecha nisms in the fibre that can discriminate the higher-order modes (HOMs) from the desired fundamental mode. This can be done by either introducing losses for the HOMs39,40 or by reducing the overlap of the HOMs with the doped region by, for example, concentrating the active material just in the central section of the core41,42. A particularly promising new approach for realizing very-large-mode-area fibres (that is, fibres with mode field diameters >50 μm) is the delocalization of HOMs43. In this approach, the fibre design ensures that most of the HOM energy is located outside the doped core so that HOMs cannot be eficiently excited, and they will also have a significantly lower gain than the fundamental mode. There are currently two main representative designs for this approach: the distributed mode filter ing rod44, which achieves delocalization by resonantly coupling the HOMs outside the core, and large-pitch fibres45, where the delocaliza tion is assisted by avoided crossings46. In particular, a core diameter of 130 μm has been demonstrated in a large-pitch fibre design, which represents the largest efectively single mode fibre to date. In addition, large-pitch fibres hold several other records, including a pulse energy of over 2 mJ in a femtosecond pulse47, and a pulse energy of 26 mJ in a Q-switched system possessing simultaneously an average power of 100 W and a mode field diameter of 100 μm (ref. 48).

Another way to mitigate nonlinear efects in pulsed fibre systems is to stretch the energy in the time domain, which reduces the peak pulse energy. This strategy is employed in chirped-pulse amplification systems49: pulses are first stretched in time, then amplified in a fibre system, and finally recompressed to obtain pulse durations close to the original. As this method reduces the peak pulse power in the fibre core, it ofers a way to circumvent the self-focusing limit. State-of-the-art chirped-pulse amplification systems now incor porate the latest very-large-mode-area fibre designs, thus further delaying the onset of nonlinear efects. A peak output power of \~3.8 GW has been demonstrated by this approach47.

Around 2007, with the development of these state-of-the-art chirped-pulse amplification systems, laser fibres appeared to be entering a golden era as it seemed that both their output power and pulse energy could be significantly increased. In fact, an analysis of the power scalability of fibre lasers conducted in 2008 that accounted for nonlinear and thermal limits predicted that it would be possible to achieve an output power of up to 36 kW for a difraction-limited beam from a single-fibre emitter, provided that the mode field diameter could be scaled arbitrarily50. Interestingly, subsequent experimental results failed to live up to these predictions. The evolution of the best values achieved for single-emitter femtosecond fibre lasers shown in Fig. 3 clearly shows an apparent trade-of between average power and pulse energy (as indicated by the dotted diagonal line). When in about 2009 the fibre laser community sought to extend the development of their systems across the dotted line in Fig. 3, by moving in the direction indicated by the arrow, a new unexpected limitation arose, namely mode instabilities51. This new limitation, which is the focus of the next section, limits the maximum average power obtainable from a particular fibre laser.

## Present limitations: mode instabilities

Mode instabilities represent a completely new type of limitation in the sense that they restrict the maximum average power that can be generated by a fibre laser, rather than capping the peak intensity. Therefore, all the above-described strategies for mitigating nonlinear efects do not significantly afect mode instabilities. In this respect, the fibre laser community had to start from scratch when seeking to understand mode instabilities and develop mitigation strategies for them.

Mode instabilities refer to the fluctuations of normally stable high-quality beams emitted by high-power fibre lasers observed above a certain average power threshold51. This is illustrated in Fig. 4, where some video frames are presented to convey an impression of how mode instabilities look like in real life. As schematically presented there, once the average output power exceeds a certain threshold, the beam shape starts to fluctuate on a millisecond timescale. When the output power is reduced below the threshold, the output beam becomes stable again. As the output average power is increased, three regimes of operation have been identified52: a stable regime, a transition region and a chaotic regime. The stable regime occurs below the threshold, where the output beam has a high quality and pointing stability. The transition regime is located directly above the threshold and is characterized by well-defined periodic fluctuations of the output beam. Finally, further increasing the power induces chaotic fluctuations in the output beam shape.

Mode instabilities do not occur exclusively in optical fibres, rather they seem to be related to phenomena observed in several other systems, such as the beam distortions that appear in hollow-core compression stages53 and the instabilities observed in enhancement cavities54. Possibly the most closely related efect is the so-called stimulated thermal Rayleigh scattering typically observed in atmospheric propagation and in some liquids and glasses55. Even though efective ways of countering most of these efects have yet to be found, active fibres have a good chance of overcoming the limitations imposed by mode instabilities through wise engineering of their waveguide characteristics.

The first step in solving any problem is to understand its origin. Therefore, research groups around the world have carried out significant research over the last four years to seek to determine the physics behind this puzzling efect. Shortly after the first published observation of mode instabilities15, it was proposed that its origin lies in a periodic modulation of the refractive index profile of the fibre caused by modal interference56. At that time, it was suggested that the index change originated from either the thermo-optic efect or the Kramers–Kronig relation. A few months later, its origin was found to be most likely thermal57. Based on this perspective, the process leading to the modulation of the refractive index of the active fibre58 is schematically represented in Fig. 5. As mentioned above, large-mode-area and very-large-mode-area fibres are essentially multimode waveguides. Therefore, when light is injected into the core of these fibres the fundamental mode and one or more HOMs will be excited. As the fundamental mode and a HOM propagate down the fibre, they will interfere coherently, creating a quasi-periodic interference intensity pattern (Fig.  5a). Such an interference pattern will deplete the inversion in such a way that the resulting inversion pattern will resemble the interference intensity pattern (Fig. 5b). This inhomogeneous inversion pattern will, in turn, give rise to a three-dimensional temperature profile that contains periodic features (Fig. 5c), which, through the thermo-optic efect, will be converted into a quasi-periodic variation of the refractive index of the fibre (Fig. 5d). This refractive index modulation of the active fibre acts as a grating, which, as it is generated by modal interference, will always have the appropriate period to transfer energy between the interfering modes. However, Smith and Smith pointed out that the period alone is not suficient to ensure that energy is transferred between the modes: an additional phase shift between the interference intensity pattern and the thermally induced index grating is also required57.

![](images/3a866e8ec351bbde0fd1c1543bff6a7f6e60bb518c7c5eb4db9734600bf63fc5.jpg)  
Figure 4 | Schematic of mode instabilities. When a fibre laser is operated below a certain average power threshold (whose value depends on the particular characteristics of the laser), the output beam is stable and has a high quality (left-hand side). However, when the output average power crosses the threshold, the output beam shape starts to fluctuate with time and the beam quality is degraded (right-hand side).

There is an ongoing debate about the physical origin of this phase shift. Smith and Smith proposed that the excitation of a fundamental mode and a HOM with a slightly diferent frequency will give rise to a moving interference intensity pattern57. They showed that if the HOM is frequency downshifted with respect to the fundamental mode by \~1 kHz, the interference pattern will move down the fibre and the thermally induced index grating will follow the interference pattern with a certain delay resulting from the finite thermal conductivity of silica. This creates the necessary conditions for the energy to flow from the fundamental mode to the HOM. The origin of the frequency-downshifted HOM was initially unclear; both quantum noise and amplified spontaneous emission were proposed as possible sources. However, it now seems that the amplitude relative intensity noise in the system is the most likely origin59. On the other hand, there is an alternative explanation for the origin of the phase shift that does not require any frequency diference between the fundamental mode and the HOM at the beginning of the fibre. In this explanation, a strong quasi-static modulation of the refractive index is created in the fibre with increasing power. In this case, if a transient arrives (for example, an increase in the pump power), there might come a point at which the strong modulation of the index profile creates non-adiabatic waveguide changes60. At that moment, the beam will be unable to follow the waveguide changes and hence it will become out of phase with them, thus creating the necessary conditions for energy transfer between the fundamental mode and the HOM. In this theory, it is not completely clear yet whether, once started, the instabilities will be self-sustaining or if they need some kind of very small perturbation (for example, noise) to continue. In any case, the main diference between this theory and the previous one is that the quasi-static grating plays a major role in determining the threshold and the behaviour of mode instabilities.

Several numerical models have been developed based on these two theories59–66. All models can reproduce the sharp threshold for the onset of mode instabilities, but not all of them are able to repli cate fully the details of the experimental observations (such as the existence of the three regimes). Models based on the existence of a frequency-downshifted HOM (using a steady periodic approach)6 have been able to demonstrate the physical feasibility of this proposal, but they tend to predict a nearly complete energy transfer to the HOM above the threshold, which has not been experimentally observed. On the other hand, complex transient models based on the coupled-mode theory62,64 or on beam propagation methods60,63 coupled with the three-dimensionally resolved rate and thermal equations have shown that the grating movement can be initiated without an initial frequency diference between the HOM and the fundamental mode. However, it has been recently speculated that numerical noise in those models might act as a kind of artificial quantum noise, which ultimately gives rise to the movement of the interference pattern63; this point is still unclear. In any case, these models are able to well reproduce the existence of the three operating regimes observed in the experiments, an indication that they capture more details of the physics of mode instabilities than models based on the steady periodic approach.

![](images/d3935a9c04e35783a3c456816901c734f0da35a1b6daf4be9cb62b04ea238c96.jpg)

![](images/7ce945b9c93bea5407ef3ad6f523580e6725736d0176ab8cb19e6b376c0361de.jpg)

![](images/eb0193d5dadc2d05bd90874a788951bcaab23b1e334cb001007410ab60d7712a.jpg)

![](images/4109ed751b1b1e9a28c9ca0be4e42c6a3bf9b8ce478628e2d803b23e093675d6.jpg)  
Figure 5 | Process leading to the creation of a thermally induced index grating in an active fibre. a, When two transverse modes are excited, they create a quasi-periodic intensity pattern along the fibre because of modal interference. b, The interference intensity pattern interacts with the active material, leading to an inversion profile that mimics it and hence has the same periodic features. c, The inversion profile results in a temperature profile with periodic features. d, The three-dimensional temperature profile is transformed into a quasi-periodic index change (grating) via the thermo-optic efect.

Although all these models provide invaluable insights into the physics and origin of mode instabilities, they are generally too computationally intensive to evaluate the impact of potential mitigation strategies efectively. For such a purpose, a quick and easy way of determining the threshold is preferable, even if it sacrifices a certain degree of accuracy. Several semi-analytic formulas have been developed for this purpose65,67. This, together with further refinement of the models, has recently led to the first detailed proposals of mitigation strategies for mode instabilities67,68. These strategies include reducing the quantum defect heating in the active fibre by bringing the signal and pump wavelengths closer together67, reducing the pump absorption and exploiting gain saturation67,68, and designing fibres with confined doping64,65. These methods are predicted to increase the mode instability threshold by a factor of about two to three based on realistic parameters. Although these ideas are likely to raise the threshold in silica fibres, the most efective way of increasing the mode instability threshold of fibre lasers in the long term will be to change the fibre host material. Thus, using materials with a higher thermal conductivity and/or smaller thermo-optic coeficients (for example, yttrium aluminium garnet) can potentially increase the threshold by one order of magnitude. The first fibres made of crystalline materials have been experimentally demonstrated69, but there is still a long way before this technology will be mature enough to be useful for high-power fibre lasers.

Not all methods for increasing the threshold of mode instabilities are based on theory; there have been some successful experimental demonstrations of threshold increases. Most of these experi ments involve novel fibre designs with an improved delocalization of HOMs43–45, or fibres with confined doping and reduced pump absorption42,64,70. On average, these novel fibre designs have increased the mode instability threshold by a factor of nearly two. Moreover, very recently, a new method for stabilizing the beam above the threshold has been reported71. This method uses an acousto-optic deflector to change the excitation conditions of the fibre dynamically. Then, based on analysis of the output beam characteristics in a control unit, the signal applied to the acousto-optic deflector is tailored to maximize the beam quality and pointing stability of the output. Using this system, it was possible to stabilize the beam at output powers up to three times higher than the mode instability threshold.

Mode instabilities currently represent the main challenge for fibre laser technology, but we are convinced that this limitation can be overcome through aggressive research and innovative ideas by researchers around the world.

## Summary

The unparalleled increase in the output average power of fibre lasers has been realized through the eforts of many researchers around the world striving to unlock the potential of this extraordinary active medium. However, the path to the high performance that now characterizes fibre laser technology has not been easy. At many points along the way, the fibre laser community has faced challenges that threatened to arrest the development of this technology. However, researchers have always been able to find appropriate solutions to overcome the limitations they encountered, and with each new development the boundaries of what was believed to be possible in terms of performance were set higher. This past history of successes is the best basis for believing that the fibre laser community will also be able to overcome the limitations imposed by mode instabilities. They currently represent a tremendous challenge, but researchers around the world have promptly tackled this problem, and the first mitigation strategies have already been proposed and demonstrated. We can thus be confident that the average output power of fibre lasers will start to rise again soon. Although mode instabilities are a severe limitation today, they might also represent a future opportunity. The same physical mechanisms responsible for the degradation of the beam quality could, in principle, be used to transfer energy from the HOM to the fundamental mode. Thus, the fibre laser community would have at their disposal the ultimate tool for cleaning the output beam of their systems, which could enable the highest possible beam quality to be realized under any circumstances. This would once again push the boundaries of what is believed to be possible with fibre laser technology still further.

Received 29 July 2013; accepted 2 September 2013; published online 20 October 2013

## References

1. Gloge, D. Optical fibres for communication. Appl. Opt. 13, 249–254 (1974).

2. Kao, C. K. & Davies, T. W. Spectroscopic studies of ultra-low loss optical glasses I: single beam method. J. Sci. Instrum. 21, 1063–1068 (1968).

3. Kapron, F. P. & Keck, D. B. Pulse transmission through a dielectric optical waveguide. Appl. Opt. 10, 1519–1523 (1971).

4. Snitzer, E. Proposed fibre cavities for optical masers. J. App. Phys. 32, 36–39 (1961).

5. Snitzer, E. Neodymium glass laser in Proc. Third Int. Congress Quant. Electron. (eds Grivet, P. & Bloembergen, N.) 999–1019 (Columbia Univ. Press, 1964).

6. Poole, S. B., Payne, D. N. & Fermann, M. E. Fabrication of low-loss optical fibres containing rare-earth ions. Electron. Lett. 21, 737–738 (1985).

7. Mears, R. J., Reekie, L., Poole, S. B. & Payne, D. N. Neodymium-doped silica single-mode fibre laser. Electron. Lett. 21, 738–740 (1985).

8. Snitzer, E., Po, H., Hakimi, F., Tumminelli, R. & McCollum, B. C. Double clad, ofset core Nd fibre laser. Paper PD5 in Proc. Opt. Fib. Sensors 2 (OSA, 1988). 9. Maurer, R. Optical waveguide light source. US patent 3,808,549 (1974).

10. Minelly, J. D., Taylor, E. R., Jedrzejewski, K. P., Wang, J. & Payne, D. N. Laserdiode-pumped Nd-doped fibre laser with output power>lW. Paper 246 in Proc. CLEO (1992).

11. Dominic, V. et al. 110 W fibre laser. Electron. Lett. 35, 1158–1160 (1999).

12. Jeong, Y., Sahu, J. K., Payne, D. N. & Nilsson, J. Ytterbium-doped large-core fibre laser with 1 kW of continuous-wave output power. Electron. Lett. 40, 470–472 (2004).

13. Gapontsev, V., Fomin, F. A. & Abramov, M. Difraction limited ultra-highpower fibre lasers. Paper AWA1 in Proc. Adv. Solid-State Photon. Topical Meeting (OSA, 2010).

14. Röser, F. et al. 131 W 220 fs fibre laser system. Opt. Lett. 30, 2754–2756 (2005).

15. Eidam, T. et al. Femtosecond fibre CPA system emitting 830 W average output power. Opt. Lett. 35, 94–96 (2010).

16. Erdogan, T. Fibre grating spectra. J. Lightwave Tech. 15, 1277–1294 (1997).

17. Pask, H. M. et al. Ytterbium-doped silica fibre lasers: versatile sources for the 1–12 μm region. IEEE J. Sel. Top. Quant. Electron. 1, 2–13 (1995).

18. Minelly, J. D. et al. High gain fibre power amplifier tandem-pumped by a 3 W multistripe diode. In Proc. Opt. Fib. Commun. Conf. 32–33 (IEEE, 1992).

19. Agrawal, G. P. Nonlinear Fibre Optics (Academic, 1995).

20. Kobyakov, A., Sauer, M. & Chowdhury, D. Stimulated Brillouin scattering in optical fibres. Adv. Opt. Photon. 2, 1–59 (2010).

21. Melo, M., Berendt, M. O. & Sousa, J. M. High gain fibre power amplifier tandem-pumped by a 3 W multistripe diode. Paper 86011P in Proc. Fib. Lasers X: Technol., Systems, & Apps (SPIE, 2013).

22. Horley, R. et al. Exploration of performance limits of fibre laser technology for directed energy applications. In Solid State and Diode Laser Technol. Rev (DEPS, 2008).

23. Li, M. et al. Al/Ge co-doped large mode area fibre with high SBS threshold Opt. Express 15, 8290–8299 (2007).

24. Mermelstein, M. D. et al. 11.2 dB SBS gain suppression in a large mode area Yb-doped optical fibre. Proc. of Fibre Lasers V: Technol, Systems, & Apps 6873, U63–U69 (SPIE, 2008).

25. Smith, R. G. Optical power handling capacity of low loss optical fibres as determined by stimulated Raman and Brillouin scattering. Appl. Opt. 11, 2489–2494 (1972).

26. Jauregui, C., Limpert, J. & Tünnermann, A. Derivation of Raman threshold formulas for CW double-clad fibre amplifiers. Opt. Express 17, 8476–8490 (2009).

27. Nodop, D., Jauregui, C., Jansen, F., Limpert, J. & Tünnermann, A. Suppression of stimulated Raman scattering employing long period gratings in double-clad fibre amplifiers. Opt. Lett. 35, 2982–2984 (2010).

28. Kim, J., Dupriez, P., Codemard, C., Nilsson, J. & Sahu, J. K. Suppression of stimulated Raman scattering in a high power Yb-doped fibre amplifier using a W-type core with fundamental mode cut-of. Opt. Express 14, 5103–5113 (2006).

29. Alkeskjold, T. T. Large-mode-area ytterbium-doped fibre amplifier with distributed narrow spectral filtering and reduced bend sensitivity. Opt. Express 17, 16394–16405 (2009).

30. Stolen, R. H. & Lin, C. Self-phase-modulation in silica optical fibres. Phys. Rev. A 17, 1448–1453 (1978).

31. Lozovoy, V. V., Pastirk, I. & Dantus, M. Multiphoton intrapulse interference. IV. Ultrashort laser pulse spectral phase characterization and compensation. Opt. Lett. 29, 775–777 (2004).

32. Farrow, R. L., Kliner, D. A. V., Hadley, G. R. & Smith, A. V. Peak-power limits on fibre amplifiers imposed by self-focusing. Opt. Lett. 31, 3423–3425 (2006).

33. Schimpf, D. N. et al. Circular versus linear polarization in laser-amplifiers with Kerr-nonlinearity. Opt. Express 17, 18774–18781 (2009).

34. Richardson, D. J., Nilsson, J. & Clarkson, W. A. High power fibre lasers: current status and future perspectives. J. Opt. Soc. Am. B 27, B63–B92 (2010).

35. Fibich, G. & Gaeta, A. L. Critical power for self-focusing in bulk media and in hollow waveguides. Opt. Lett. 25, 335–337 (2000).

36. Limpert, J. et al. High-power rod-type photonic crystal fibre laser. Opt. Express 13, 1055–1058 (2005).

37. Di Teodoro, F., Hemmat, M. K., Morais, J. & Cheung, E. C. High peak power operation of a 100µm-core Yb-doped rod-type photonic crystal fibre amplifier. Paper 758006 in Proc. Fib. Lasers VII: Technol., Systems, & Apps (SPIE, 2010).

38. Ramachandran, S. et al. Light propagation with ultralarge modal areas in optical fibres. Opt. Lett. 31, 1797–1799 (2006).

39. Liu, C.-H. et al. Efectively single-mode chirally-coupled core fibre. Paper ME2 in Proc. Adv. Solid-State Photon. (OSA, 2007).

40. Koplow, J. P., Kliner, D. A. V. & Goldberg, L. Single-mode operation of a coiled multimode fibre amplifier. Opt. Lett. 25, 442–444 (2000).

41. Marciante, J. R. Gain filtering for single-spatial-mode operation of large-modearea fibre amplifiers. IEEE J. Sel. Top. Quant. Electron. 15, 30–36 (2009).

42. Eidam, T. et al. Preferential gain photonic-crystal fibre for mode stabilization at high average powers. Opt. Express 19, 8656–8661 (2011).

43. Limpert, J. et al. Yb-doped large-pitch fibres: efective single-mode operation based on higher-order mode delocalisation. Light: Sci. & Apps 1, 1–5 (2012).

44. Laurila, M. et al. Distributed mode filtering rod fibre amplifier delivering 292W with improved mode stability. Opt. Express 20, 5742–5753 (2012).

45. Stutzki, F. et al. High average power large-pitch fibre amplifier with robust single-mode operation. Opt. Lett. 36, 689–691 (2011).

46. Jansen, F., Stutzki, F., Jauregui, C., Limpert, J. & Tünnermann, A. Avoided crossings in photonic crystal fibres. Opt. Express 19, 13578–13589 (2011).

47. Eidam, T. et al. Fibre chirped-pulse amplification system emitting 3.8 GW peak power. Opt. Express 19, 255–260 (2011).

48. Stutzki, F. et al. 26 mJ, 130 W Q-switched fibre-laser system with neardifraction-limited beam quality. Opt. Lett. 37, 1073–1075 (2012).

49. Strickland, D. & Mourou, G. Compression of amplified chirped optical pulses. Opt. Commun. 56, 219–221 (1985).

50. Dawson, J. W. et al. Analysis of the scalability of difraction-limited fibre lasers and amplifiers to high average power. Opt. Express 16, 13240–13266 (2008).

51. Eidam, T. et al. Experimental observations of the threshold-like onset of mode instabilities in high power fibre amplifiers. Opt. Express 19, 13218–13224 (2011).

52. Otto, H.-J. et al. Temporal dynamics of mode-instabilities in high-power fibre lasers and amplifiers. Opt. Express 20, 15710–15722 (2012).

53. Malvache, A., Chen, X., Durfee, C. G., Jullien, A. & Lopez-Martens, R. Multi-mJ pulse compression in hollow fibres using circular polarization. Appl. Phys. B 104, 5–9 (2011).

54. Allison, T. K., Cingöz, A., Yost, D. C. & Ye, J. Extreme nonlinear optics in a femtosecond enhancement cavity. Phys. Rev. Lett. 107, 183903 (2011).

55. Mack, M. E. Stimulated thermal light scattering in the picosecond regime. Phys. Rev. Lett. 22, 13–15 (1969).

56. Jauregui, C., Eidam, T., Limpert, J. & Tünnermann, A. Impact of moda interference on the beam quality of high-power fibre amplifiers. Opt. Express 19, 3258–3271 (2011).

57. Smith, A. V. & Smith, J. J. Mode instability in high power fibre amplifiers. Opt. Express 19, 10180–10192 (2011).

58. Jauregui, C. et al. Temperature-induced index gratings and their impact on mode instabilities in high-power fibre laser systems. Opt. Express 20, 440–451 (2012).

59. Hansen, K. R., Alkeskjold, T. T., Broeng, J. & Lægsgaard, J. Theoretical analysis of mode instability in high-power fibre amplifiers. Opt. Express 21, 1944–1971 (2013).

60. Jauregui, C. et al. Physical origin of mode instabilities in high-power fibre laser systems. Opt. Express 20, 12912–12925 (2012).

61. Smith, A. V. & Smith, J. J. Steady-periodic method for modeling mode instability in fibre amplifiers. Opt. Express 21, 2606–2623 (2013).

62. Ward, B. G. et al. Origin of thermal modal instabilities in large mode area fibre amplifiers. Opt. Express 20, 11407–11422 (2012).

63. Ward, B. G. Modeling of transient modal instability in fibre amplifiers. Opt. Express 21, 12053–12067 (2013).

64. Naderi, S., Dajani, I., Madden, T. & Robin, C. Investigations of modal instabilities in fibre amplifiers through detailed numerical simulations. Opt. Express 21, 16111–16129 (2013).

65. Hansen, K. R., Alkeskjold, T. T., Broeng, J. & Lægsgaard, J. Thermally induced mode coupling in rare-earth doped fibre amplifiers. Opt. Lett. 37, 2382–2384 (2012).

66. Dong, L. Stimulated thermal Rayleigh scattering in optical fibres. Opt. Express 21, 2642–2656 (2013).

67. Jauregui, C. et al. Passive mitigation strategies for mode instabilities in high-power fibre laser systems. Opt. Express 21, 19375–19386 (2013).

68. Smith, A. V. & Smith, J. J. Increasing mode instability thresholds of fibre amplifiers by gain saturation. Opt. Express 21, 15168–15182 (2013).

69. Ballato, J. et al. Reactive molten core fabrication of glass-clad amorphous and crystalline oxide optical fibres. Opt. Mater. Express 2, 153–160 (2012).

70. Robin, C., Dajani, I., Zeringue, C., Ward, B. & Lanari, A. Gain-tailored SBS suppressing photonic crystal fibres for high power applications. Paper 82371D in Proc. Fib. Lasers IX: Technol., Systems, and Apps (SPIE, 2012).

71. Otto, H.-J. et al. Controlling mode instabilities by dynamic mode excitation with an acousto-optic deflector. Opt. Express 21, 17285–17298 (2013).

## Acknowledgements

The authors acknowledge funding from the German Federal Ministry of Education and Research (BMBF), the European Research Council under the European Union’s Seventh Framework Programme (FP7/2007–2013)/ERC grant agreement no. 240460 ‘PECS’, the Thuringian Ministry for Economy, Labour and Technology (TMWAT, project no. 2011FGR0103) with a European Social Fund (ESF) grant, and the Thuringian Ministry of Education, Science and Culture (TMBWK) under contrac B514-10061 (green photonics).

## Additional information

Reprints and permissions information is available at www.nature.com/reprints. Correspondence and requests should be addressed to C.J.

## Competing financial interests

The authors declare no competing financial interests