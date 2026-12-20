Thermal effects and their mitigation in end-pumped solid-state lasers

This article has been downloaded from IOPscience. Please scroll down to see the full text article.

2001 J. Phys. D: Appl. Phys. 34 2381

(http://iopscience.iop.org/0022-3727/34/16/302)

View the table of contents for this issue, or go to the journal homepage for more

Download details:

IP Address: 193.1.100.108

The article was downloaded on 15/06/2013 at 19:43

Please note that terms and conditions apply.

J. Phys. D: Appl. Phys. 34 (2001) 2381–2395

# Thermal effects and their mitigation in end-pumped solid-state lasers

W A Clarkson

Optoelectronics Research Centre, University of Southampton, Southampton SO17 1BJ, UK

E-mail: wac@orc.soton.ac.uk

Received 2 April 2001

Published 7 August 2001

Online at stacks.iop.org/JPhysD/34/2381

## Abstract

Degradation in beam quality due to aberrated thermal lensing and depolarization loss due to stress induced birefringence in end-pumped edge-cooled solid-state lasers are investigated. A simple model for the dependence of thermal lensing and degradation in beam quality on the transverse intensity profile of the pump beam is presented. Experimental measurements of thermal lensing, degradation in beam quality and depolarization loss in a diode-bar-end-pumped Nd:YAG rod support the main predictions of the model and, in addition, show that there can be significant extra heating under non-lasing conditions compared to lasing conditions. The role of energy transfer upconversion as a mechanism for additional heat loading under non-lasing conditions is considered. Finally, various strategies for limiting the impact of thermal lensing and thermally induced birefringence on laser performance in simple end-pumped cavity configurations are reviewed.

## 1. Introduction

Scaling of the output power and brightness of diode-pumped solid-state laser sources to meet the needs of ever demanding applications continues to preoccupy many within the laser community. At relatively low powers (less than a few watts), the use of end-pumped rather than side-pumped configurations has been preferred owing to the much higher efficiencies achievable, enormous flexibility in resonator design, diversity of operating wavelength and the relative ease with which fundamental transverse mode and linearly polarized operation can be selected. These advantages have enabled the development of many novel diode-pumped solidstate laser devices ranging from very compact monolithic single-frequency lasers (e.g. [1–3]) to reliable mode-locked lasers (e.g. [4]). Scaling end-pumped lasers to higher powers, whilst retaining the attractive features of lower power lasers, has proved to be rather difficult, primarily for two reasons. Firstly, the highly elliptical and unfriendly nature of the output beams from high-power diode-bar pump sources makes it difficult to focus to the small beam sizes required for efficient operation of end-pumped lasers. To some extent this problem has been solved by the development of novel beam shaping and focusing schemes (e.g. the two-mirror beam shaper [5]) which re-configure the pump beam with nearly equal M<sup>2</sup> parameters in orthogonal planes and without a significant loss in brightness, allowing tight focusing. The resulting pump brightness, although much lower than for low-power singlemode diodes, is still high enough for efficient end-pumped operation of many low-gain and quasi-three-level lasers (e.g. [6, 7]).

The main problem hindering brightness scaling of diodepumped solid-state lasers is heat generation within the laser medium, which leads to a spatial variation in temperature, and consequently internal stresses within the laser material and, in addition, deformation of the laser rod end faces due to differential expansion [8]. The net result is beam distortion due to thermal lensing, depolarization loss due to stress induced birefringence and ultimately catastrophic failure due fracture of the laser rod, if the thermally induced stress exceeds the tensile strength of the laser material. The relative extent to which these effects are detrimental to laser performance depends on a number offactors including thermomechanical and thermo-optical properties of the laser material, pump deposition profile, laser medium geometry, resonator configuration and heat-sinking arrangement. In end-pumped solid-state lasers the requirement for small focused pump beam sizes leads to a very high pump deposition density and hence a high thermal loading density. This in turn leads to very strong thermal lensing and thermally induced birefringence which can both be detrimental to laser performance. However, depending on the properties of the laser material, the most serious problem is usually the highly aberrated nature of thermal lensing in end-pumped lasers due to the ‘Gaussian-like’ transverse intensity profile of the pump beam [9–11], which can lead to a degradation in beam quality. The latter problem makes it extremely difficult to scale laser power whilst maintaining good beam quality and high efficiency. The study of heat generation and its detrimental effects on laser performance has been the focus of much research, with a view to establishing effective ways to scale output power without compromising beam quality. Indeed, this research has led to many novel laser configurations, including side-pumped ‘zig-zag’ slab lasers [12], side-pumped rod lasers with diffuse pump reflectors to allow very uniform pump deposition [13], and face-cooled thin disk lasers [14], all with improved $\mathrm { T E M } _ { o o }$ performance compared to conventional end-pumped designs, but often at the expense of increased complexity and reduced flexibility. There are still many situations where conventional end-pumped solidstate lasers with compact resonator designs are preferred due their comparative simplicity, and their potential for efficient operation on low-gain and quasi-three-level transitions and hence a diverse range of operating wavelengths. Formulation of a design strategy to alleviate the problems associated with heat generation, whilst maintaining overall simplicity ofdesign and low cavity losses, is essential if these devices are to realize their applications potential.

This paper reviews the problem of heat generation in end-pumped solid-state lasers and provides a simple, approximate analytical guide to thermal lensing behaviour and its effect on laser beam quality in an edge-cooled rod. In addition, the role of energy-transfer-upconversion as a possible mechanism for extra heat generation is also considered. Experimental measurements of thermal lensing, degradation in beam quality and depolarization loss due to thermally induced birefringence in an end-pumped Nd:YAG rod under various operating conditions are presented. These results support the main predictions of the model and provide further detailed information on the deleterious effects of heat loading in end-pumped lasers, thus serving as a useful guide in their avoidance. Finally, a number of simple strategies for minimizing the detrimental effects ofaberrated thermal lensing and thermally induced birefringence in end-pumped lasers are reviewed.

## 2. Thermal effects in end-pumped lasers

We begin by considering in more detail the adverse effects of heat generation within end-pumped solid-state lasers. In the discussion which follows we restrict our consideration to lasers with edge-cooled rods of cylindrical geometry (figure 1). The attraction of edge cooling is the relative simplicity of its implementation, but it has the disadvantage of strong thermal lensing due to predominantly radial heat flow.

## 2.1. Thermal lensing

To allow the formulation of appropriate resonator design strategies for achieving efficient $\mathrm { T E M } _ { o o }$ operation and minimizing beam distortion, a detailed knowledge of thermal lensing in an end-pumped laser is needed. In general, this can be quite difficult as it requires either accurate measurement of the thermally induced phase difference as a function of transverse position, or, if the values of all the required parameters are known, a numerical calculation of thermal lensing taking into account the various contributing factors. Alternatively, if axial heat flow is neglected and consideration is limited to the contribution to thermal lensing due to the temperature dependence of the refractive index, then an approximate expression for the thermal lens focal length, $f _ { t h } ,$ for an edge-cooled laser rod, end-pumped by a pump beam with arbitrary intensity profile $I _ { p } ( r )$ can be derived by extending the analysis of [15], as shown in appendix A. The resulting expression is

$$
f _ {t h} (r) = \frac {2 \pi K _ {c} r ^ {2}}{P _ {p} \gamma \eta_ {a b s} (\mathrm{d} n / \mathrm{d} T) s (r)}\tag{1}
$$

where $K _ { c }$ is the thermal conductivity of the laser material, $P _ { p }$ is the incident pump power, $\eta _ { a b s }$ is the fraction of pump power absorbed in the laser rod, $\mathrm { d } n / \mathrm { d } T$ is the change of refractive index with temperature, γ is the fraction of absorbed pump power dissipated as heat and $s ( r )$ is the fraction of pump power contained within a disc of radius r given by

$$
s (r) = \frac {2 \pi}{P _ {p}} \int_ {0} ^ {r} r ^ {\prime} I _ {p} \left(r ^ {\prime}\right) \mathrm{d} r ^ {\prime}.\tag{2}
$$

The main contribution to heat generation in diode-pumped lasers is usually considered to be quantum defect heating, i.e. due to the energy difference between the pump and the emitted photon [8]. However, in addition there are a number of other mechanisms (e.g. concentration quenching [16], non-radiative sites [17] and energy-transfer-upconversion [18]) which can all lead to significant extra heat loading. In addition to the temperature dependence of the refractive index, contributions to thermal lensing may also arise due to end-face curvature and stress-induced refractive index changes [8]. The relative importance of these contributions depends on the thermomechanical and thermo-optical properties of the laser material. In end-pumped Nd:YAG lasers, the refractive index variation with temperature accounts for over 80% of the contribution to thermal lensing [19]. However, for other laser materials (e.g. Nd:YLF) it may be necessary to take account of the contributions to thermal lensing due to end-face curvature and the stress dependence of the refractive index as well.

In general, it can be seen from equation (1) that the focal length $f _ { t h } ( r )$ varies radially. This is a consequence of the non-uniform transverse intensity profile of the pump beam and hence the non-parabolic phase aberrations which result. Thus, a rapidly varying focal length with radial position implies a highly aberrated thermal lens which will severely degrade laser beam quality. In addition, from (1) and (2), it can be seen that for a ‘Gaussian-like’ pump beam, the shortest focal length is at $r = 0$ and is given by $f _ { t h } ( 0 ) = K _ { c } / ( \gamma \eta _ { a b s } I _ { p } ( 0 ) \mathrm { d } n / \mathrm { d } T )$ where $I _ { p } ( 0 )$ ) is the maximum intensity of the pump beam (i.e. at $r \ : = \ : 0 )$ , and the focal length increases with increasing r. Thus, a pump beam with a relatively high on-axis intensity compared to its wings will lead to both a strong and a very highly aberrated thermal lens. As an example we consider the special cases of ‘top-hat’ and Gaussian pump beam profiles.

2.1.1. ‘Top-hat’ pump beam profile. For a pump beam of radius $w _ { p }$ with uniform intensity $I _ { p } = P _ { p } / \pi w _ { p } ^ { 2 }$ for $r \leqslant w _ { p }$ and $I _ { p } = 0 \ : \mathrm { f o r } r > w _ { p } ,$ , then from (1), we obtain the following expressions for thermal lens focal length

$$
f _ {t h} (r) = \frac {2 \pi K _ {c} w _ {p} ^ {2}}{P _ {p} \gamma \eta_ {a b s} (\mathrm{d} n / \mathrm{d} T)} \quad (r \leqslant w _ {p})\tag{3}
$$

$$
f _ {t h} (r) = \frac {2 \pi K _ {c} r ^ {2}}{P _ {p} \gamma \eta_ {a b s} (\mathrm{d} n / \mathrm{d} T)} \quad (r > w _ {p}).\tag{4}
$$

From (3) and (4) it can be seen that the lens has no highorder phase aberration within the pumped region $( \mathrm { i . e . } \ f _ { t h }$ has a constant value independent of r), but is highly aberrated for $r > w _ { p } ,$ , where $f _ { t h }$ is proportional to $r ^ { 2 }$ . This indicates that a laser beam with mode size $w _ { L } < w _ { p }$ will not experience any degradation in beam quality.

2.1.2. Gaussian pump beam profile. For a pump beam with a Gaussian intensity profile, $\begin{array} { r l } { I _ { p } ( r ) } & { { } = } \end{array}$ $( 2 P _ { p } / \pi w _ { p } ^ { 2 } ) \exp ( - 2 r ^ { 2 } / w _ { p } ^ { 2 } )$ , the corresponding expression for thermal lens focal length is

$$
f _ {t h} (r) = \frac {2 r ^ {2} f _ {t h} (0)}{w _ {p} ^ {2} [ 1 - \exp (- 2 r ^ {2} / w _ {p} ^ {2}) ]}\tag{5}
$$

where $f _ { t h } ( 0 )$ is the focal length on axis (i.e. at $r = 0 )$ and is given by

$$
f _ {t h} (0) = \frac {\pi K _ {c} w _ {p} ^ {2}}{P _ {p} \gamma \eta_ {a b s} (\mathrm{dn/dT})}.\tag{6}
$$

In contrast to the case of a ‘top-hat’ pump beam profile it can be seen from (5) and (6) that a Gaussian pump beam leads to a much more highly aberrated thermal lens, which is a factor of two stronger on axis for the same pump spot size and power dissipation. Thus, a Gaussian pump beam, whilst providing a better spatial overlap with the fundamental transverse laser mode and hence a lower threshold and higher slope efficiency [20] than a ‘top-hat’ pump beam, suffers from the disadvantage that it leads to more pronounced beam distortion and degradation in beam quality. In practice, a typical focused beam from a high-power diode source will have a transverse intensity profile that lies somewhere between Gaussian and ‘top-hat’. Precise control of the pump beam’s transverse profile is difficult and would most likely lead to a significant reduction in available pump power and brightness. However, a limited degree of re-shaping of the pump beam’s profile to reduce the aberrated nature of the thermal lens, and hence decrease beam distortion, can be achieved in a relatively simple manner by coupling the pump light into a multimode fibre.

## 2.2. Effect of thermal lensing on beam quality

An important question to consider is what power scaling limi of $\mathrm { T E M } _ { o o }$ operation is imposed by thermally induced lens aberrations and how is this limit affected by the transverse intensity profile of the pump beam. To answer this question we must first determine the degradation in beam quality which results from propagation of a laser beam through an aberrated thermal lens. The effect of quartic phase aberration in a standard spherical lens on beam quality has been analysed by Siegman [21]. In this section we apply the results of this analysis to determine the effect of quartic phase aberration on the beam quality of a Gaussian laser beam after propagating through a thermal lens generated by a pump beam with intensity profile $I _ { p } ( r )$

According to [21], a laser beam with a Gaussian intensity profile and initial beam quality factor $M _ { i } ^ { 2 }$ , after propagating through a lens of focal length $f$ which produced a phase distortion $\Delta \phi ( r )$ of the form

$$
\Delta \phi (r) = \frac {2 \pi}{\lambda} \left[ \frac {r ^ {2}}{2 f} - C _ {4} r ^ {4} \right]\tag{7}
$$

will suffer a degradation in beam quality with resultant beam quality factor $M _ { f } ^ { 2 }$ being given by

$$
M _ {f} ^ {2} = \sqrt {(M _ {i} ^ {2}) ^ {2} + (M _ {q} ^ {2}) ^ {2}}.\tag{8}
$$

Here $M _ { q } ^ { 2 }$ is due to the quartic phase aberration and is given by

$$
M _ {q} ^ {2} = \frac {8 \pi C _ {4} w _ {L} ^ {4}}{\lambda \sqrt {2}}\tag{9}
$$

and $w _ { L }$ is the beam radius and $C _ { 4 }$ is the quartic phase aberration coefficient. In general, a thermal lens produces a more complicated phase distortion than a spherical lens and hence quartic and higher-order phase aberration coefficients should be considered. However, to simplify the analysis we restrict our consideration to situations where $w _ { L } < w _ { p } ,$ , so that higherorder terms than the quartic can be neglected. The resulting expression for $M _ { q } ^ { 2 }$ for a thermal lens is then given by

$$
M _ {q} ^ {2} = \frac {\gamma \eta_ {a b s} (\mathrm{dn/dT})}{K _ {c} \lambda} \left[ \frac {\pi w _ {L} ^ {4} B}{2 \sqrt {2}} \right]\tag{10}
$$

where $B = 0 . 5 \mathrm { d } ^ { 2 } I _ { p } ( r ) / \mathrm { d } r ^ { 2 }$ at $r \ = 0 .$ . Thus, from (8) and (10) we can now estimate the degradation in beam quality which results after passage ofa laser beam through an aberrated thermal lens induced by a pump beam with arbitrary transverse intensity profile.

For a ‘top-hat’ pump beam, $B = 0$ and hence there is no degradation in beam quality, as expected. For a Gaussian pump beam, $B = 4 P _ { p } / \pi w _ { p } ^ { 4 }$ , and hence

$$
M _ {q} ^ {2} = \frac {2 P _ {p} \gamma \eta_ {a b s} (\mathrm{d} n / \mathrm{d} T)}{K _ {c} \lambda \sqrt {2}} \left(\frac {w _ {L}}{w _ {p}}\right) ^ {4}.\tag{11}
$$

The above expression indicates that in addition to its dependence on power dissipated as heat, dn/dT and $K _ { c } ,$ the degradation in beam quality also depends very strongly on the ratio of the laser beam radius to the pump beam radius, in contrast to the situation for a ‘top-hat’ pump beam profile. Choosing $w _ { L } ~ < ~ w _ { p }$ helps to reduce degradation in beam quality since the laser beam occupies only the central portion of the pumped region where the non-parabolic phase aberrations are much smaller. However, this does have the disadvantage that the laser intensity in the wings may be too low to saturate the inversion in the outer section of the pumped region leading to a reduction in efficiency.

From equation (10) and a knowledge of the pump beam’s transverse intensity profile $I _ { p } ( r )$ , we can estimate the upper limit on power dissipated as heat before the degradation in beam quality becomes significant. For example, if the initial beam quality factor $M _ { i } ^ { 2 ^ { - } } = ~ 1$ and we can tolerate a final degraded beam quality factor $M _ { f } ^ { 2 } \leqslant 1 . 1$ (i.e. $M _ { q } ^ { 2 } \leqslant 0 . 4 6 )$ so that beam remains nearly diffraction limited, then the upper limit on heat dissipation for a Gaussian pump beam is approximately given by $P _ { m a x } = 0 . 3 3 \lambda K _ { c } w _ { p } ^ { 4 } / ( w _ { L } ^ { 4 } \mathrm { d } n / \mathrm { d } T )$ For an edge-cooled Nd:YAG rod operating at 1.06 µm, endpumped by a Gaussian pump beam with ${ w _ { L } / w _ { p } = 0 . 8 }$ and assuming $K _ { c } = 1 3$ W m− $^ { - 1 } \dot { \mathrm { \bf ~ K } } ^ { - 1 } , \mathrm { d } n / \mathrm { d } T = 9 . 8 6 ^ { \dot { \mathrm { \bf ~ \alpha } } } \times 1 0 ^ { - 6 } \mathrm { \bf ~ K } ^ { - }$ 1 [8], we estimate $P _ { m a x } \leqslant 1 . 1 \ : \mathrm { W }$ . This implies that there will be an observable degradation in beam quality for absorbed pump powers of ${ \sim } 4 \ \mathrm { W } .$ . Strictly, the above analysis applies to a probe beam after only a single-pass of a pumped laser rod. In a laser the situation is rather more complicated, since there are typically two passes of the laser rod per round trip, and in addition the resonator will provide a degree of spatial filtering and hence some ‘cleaning up’ of the beam at the expense of increased loss due to diffraction. The net result will be that the value for $P _ { m a x }$ may be different from the value calculated above. Nevertheless, the above model still provides a rough guide to the level of heat dissipation at which thermally induced phase aberrations begin to have an adverse effect on beam quality and cavity loss. It is also worth noting that according to equation (11), the strategy of increasing the pump beam size to reduce the strength of the thermal lens, and hence the phase aberration coefficients, whilst keeping the ratio ${ w _ { L } / w _ { p } }$ constant, does not reduce the degradation in beam quality, and hence does not provide a route to power scaling $\mathrm { \Omega } \mathrm { _ { \mathrm { 1 } \mathrm { ~ T E M } _ { o o } } }$ operation. The explanation for this is simply that large-diameter beams with long radius of curvature wavefronts are more strongly affected by weak phase aberrations than are smaller diameter beams.

![](images/e924d60dcde42ffbbb7fb69ea845fef09dd87ccb31461ede466686243f15abc8.jpg)  
Figure 1. Heat sinking arrangement for an end-pumped, edge-cooled solid-state laser.

The value for $P _ { m a x }$ can be increased by using a pump beam profile that is more like a ‘top-hat’ beam. A very simple low loss way to achieve this is to couple the pump beam into a multimode optical fibre. Figure 2 compares the transverse beam profile of the focused output from a fibre-coupled beamshaped diode bar at 808 nm with a Gaussian intensity profile beam of the same $1 / e ^ { 2 }$ beam radius. In this example the fibre had a diameter of $2 5 0 \ \mu \mathrm { m }$ , and a numerical aperture of 0.22. The much more uniform intensity of the central portion of the fibre-coupled beam indicates that the non-parabolic phase distortion is much smaller than for the Gaussian pump beam. The calculated value for B is approximately three times smaller for the fibre-coupled pump beam, implying that much higher power scaling of $\mathrm { T E M } _ { o o }$ operation should be possible than with a Gaussian pump beam. Thus, fibre coupling of high-power diode pump sources provides a simple and effective means for reducing thermally induced aberration and hence degradation in beam quality.

![](images/7fe9ea177a3ad36b9f147cac6133d3778fd061d0f52b6d77eee86e629e43b690.jpg)  
Figure 2. Transverse intensity profiles of the focused output from a 250 µm diameter and 0.22 numerical aperture fibre-coupled diode bar and a Gaussian pump beam with equal $1 / e ^ { 2 }$ beam radii.

## 2.3. Effect ofenergy transfer upconversion

Quantum defect heating is generally considered to be the main source of heat generation, but in addition, there are a number of other mechanisms (e.g. concentration quenching [16] and energy transfer upconversion [18]), which can lead to extra heating. Energy transfer upconversion (ETU) can be a serious problem in end-pumped solid-state lasers, where the combination of a tightly focused pump beam and a short absorption length for the pump light lead to very high excitation densities, particularly when the laser is operated in a pulsed mode. The subsequent multiphonon decay following ETU can, in some cases, lead to a very dramatic increase in thermal loading and hence much stronger thermal effects. A consequence of ETU and concentration quenching is that the heat loading may change significantly depending on the resonator losses, or indeed whether the laser is operated in cw or pulsed mode. For example, in Nd:YAG [22], Nd:YLF [23] and $\mathrm { N d } { : } \mathrm { Y V O } _ { 4 }$ [24, 25] the thermal lens power can differ by more than a factor of two between lasing and non-lasing conditions. For laser materials such as Nd:YLF, with a low fracture limit, extreme care must be taken when optimizing the alignment at high pump powers, since thermal loading can increase dramatically with an unintended increase in cavity loss, which can sometimes result in fracture damage to the laser rod.

![](images/8ac33fa09ea1dd886b52267d28b10b12dfd3eb2608e004e8d3ea6d0c1c8af56b.jpg)  
Figure 3. Ratio $\Gamma _ { u c }$ of thermal lens powers with and without ETU under non-lasing conditions as a function of parameter $\beta$ for $\rho = 0 . 2 5$

In the case of Nd-doped laser materials we can estimate the thermal lens power $D _ { N L }$ in the centre of the pumped region of an edge-cooled rod under non-lasing conditions and in the presence of extra heat generation due to ETU from [23]

$$
\begin{array}{l} D _ {N L} = D _ {\max} \left\{1 - \frac {2 (1 - \rho)}{\beta} \left[ 2 (\sqrt {1 - \beta} - 1) + \ln \left(\frac {4}{\beta} \frac {\sqrt {1 + \beta} - 1}{\sqrt {1 + \beta} + 1}\right) \right] \right\} \end{array}\tag{12}
$$

where $\rho$ is the fraction of absorbed pump converted to heat in the absence of upconversion, $\beta$ is a dimensionless parameter given by

$$
\beta = \frac {8 W P _ {p} \alpha_ {p} \tau_ {f} ^ {2}}{\pi w _ {p} ^ {2} h \nu_ {p}}\tag{13}
$$

$\tau _ { f }$ is the fluorescence lifetime of the upper laser level, W is the upconversion rate parameter and $D _ { m a x } = 1 / f _ { t h } ( 0 ) \gamma =$ $P _ { p } \mathrm { d } n / \mathrm { d } T / ( \pi w _ { p } ^ { 2 } K _ { c } )$ is the maximum lens power under operating conditions where upconversion is very strong (i.e. $\beta  \infty )$ , so that all of the absorbed pump is converted to heat. It can be seen from (12) that when $\beta  0 ( \mathrm { i . e }$ . upconversion is negligible), then $D _ { N L } \to D _ { m a x } \rho .$ , as expected. Under cw lasing conditions, the inversion density and ETU are clamped at the threshold value, hence the lens power is given by the modified expression

$$
D _ {L} = D _ {N L} (P _ {p t h}) + \frac {(P _ {p} - P _ {p t h}) \rho \mathrm{d} n / \mathrm{d} T}{\pi w _ {p} ^ {2} K _ {c}}\tag{14}
$$

where $P _ { p t h }$ is the threshold pump power. Hence, under cw lasing conditions the effect of upconversion is generally much smaller than under non-lasing conditions. In general, we would like to reduce the effect of upconversion so that it has only marginal influence on thermal loading under both lasing and non-lasing conditions. Figure 3 shows the ratio $\Gamma _ { u c } = D _ { N L } / D _ { m a x } \rho$ of thermal lens powers with and without ETU under non-lasing conditions as a function ofthe parameter $\beta$ for a fractional heating $\rho = 0 . 2 5$ . To ensure the increase in lens power is less than 30% then we require $\beta \leqslant 1$ , and hence this sets an upper limit on absorbed pump power given by $P _ { p m a x } \approx \pi w _ { p } ^ { 2 } h \nu _ { p } / ( 8 W \alpha _ { p } \tau _ { f } ^ { 2 } )$ . The threshold pump power $P _ { p t h }$ for a cw four-level laser (neglecting upconversion and assuming unity pumping quantum efficiency) is approximately given by $P _ { p t h } \approx \pi w _ { p } ^ { 2 } h \nu _ { p } L _ { R } / 2 \sigma _ { e } \tau _ { f } ,$ , where $L _ { R } ,$ , the round-trip cavity loss is assumed to be $1 , \sigma _ { e }$ is the emission cross section and the laser mode radius $w _ { L } \approx w _ { p }$ . Hence, to ensure that heat loading for cw operation is not significantly increased by ETU, the ratio, ${ P _ { p t h } } / { P _ { p m a x } } \approx { 4 L _ { R } W \alpha _ { p } \tau _ { f } } / { \sigma _ { e } } \leqslant 1$ . For example, a diode-pumped YAG laser, doped with 1% Nd, operating at 1.064 µm with W $5 \times 1 0 ^ { - 1 7 } \mathrm { \ c m ^ { 3 } \ s ^ { - 1 } \ [ 1 8 ] }$ $\sigma _ { e } = 3 . 4 \times 1 0 ^ { - 1 9 } \mathrm { c m } ^ { 2 } , \tau _ { f } \approx 2 . 3 \times 1 0 ^ { - 4 } \mathrm { s } , \alpha _ { p } \approx 4 \mathrm { c m } ^ { - 1 }$ , has a ratio $P _ { p t h } / P _ { p m a x } \approx 0 . 5 L _ { R }$ , and hence does not experience any significant extra heat loading due to ETU when operated in cw mode. In contrast, a diode-pumped YLF laser doped with 1% Nd operating at 1.053 µm and with W $1 7 \times 1 0 ^ { - 1 7 } \mathrm { c m } ^ { 3 } \mathrm { s } ^ { - 1 }$ $[ 2 6 , 2 7 ] , \sigma _ { e } = 1 . 2 \times 1 0 ^ { - 1 9 } \ \mathrm { c m } ^ { 2 } , \tau _ { f } \approx 5 . 2 \times 1 0 ^ { - 4 } \ \mathrm { s } , \alpha _ { p }$ ≈ $5 \mathrm { c m } ^ { - 1 }$ , has a ratio $P _ { p t h } / P _ { p m a x } \approx 1 5 L _ { R }$ , and hence care must be taken to ensure that cavity losses are low to prevent extra heating due to ETU. Under non-lasing conditions the effect of extra heating due to ETU becomes apparent when pump intensities exceed $3 \mathrm { k W } \mathrm { c m } ^ { - 2 }$ for Nd:YAG and $0 . 1 4 \mathrm { k W } \mathrm { c m } ^ { - 2 }$ for Nd:YLF. Given that with state-of-the-art focusing schemes for high-power diode bar pump sources it is possible to produce focused pump intensities $> \bar { 3 } 0 0  { ~ \mathrm { k W } \mathrm { \ c m } ^ { - 2 } }$ , then great care must be taken to minimize the influence of ETU on laser performance, particularly when operating in pulsed mode (at low repetition rates) or when the laser is configured as an amplifier. There are various strategies for reducing ETU and its detrimental effects. One way is the use oflonger laser rods with lower active ion concentrations to reduce the upconversion parameter, and the pump absorption coefficient $\alpha _ { p } .$ , and hence the excitation density. This approach also has the added benefit ofreducing concentration quenching and hence its contribution to thermal loading, and serves to distribute the thermal load over a longer length of laser rod reducing the likelihood of damage due to stress fracture. The only disadvantage of this approach is that it places more emphasis on the need for good pump beam quality, so that the pump beam size does not increase significantly over the length of the laser rod due to diffraction.

## 3. Measurement of thermal effects

The analysis in the previous section provides a useful guide allowing thermal lens powers and the impact of high-order phase aberration on beam quality to be estimated. However, in many situations more detailed information on thermal effects may be needed to allow optimization of the laser design. In this section, we describe experimental measurements of thermal lensing, degradation in laser beam quality and depolarization loss due to thermally induced birefringence in a Nd:YAG rod end-pumped by a high-power diode bar. The results obtained provide a basis for resonator design and support the main conclusions of the previous section.

![](images/8c5342f816cdbca84edc8004550fc0de44fe49d3a2a038bb8a7fb968eeedbd9b.jpg)  
Figure 4. Mach–Zehnder interferometer for measuring thermally induced phase distortion in an end-pumped solid-state laser.

## 3.1. Measurement of thermal lensing

Measurement of thermal lensing in end-pumped lasers is complicated by the rather small transverse dimension of the lens, its highly aberrated nature, and because of effects such as ETU, which can dramatically change the thermal loading depending on the mode of operation. In many situations it is much easier to measure thermal lensing under nonlasing conditions; however due to the effect of ETU, the results may be of little value when designing a laser for cw operation. We have determined thermal lensing in a diodebar-pumped Nd:YAG rod via a measurement of the phase difference as a function of transverse position in a Mach– Zehnder interferometer (shown in figure 4). The antireflection coated Nd:YAG rod of length 10 mm was mounted in a water-cooled copper heat-sink and located in one arm of the interferometer. The Nd:YAG was pumped by a 20 W diode bar at 808 nm, the output from which was re-shaped using a two-mirror beam shaper [5] and focused through a dichroic mirror coated for high transmission at 808 nm and high reflectivity in the range 1.05–1.07 µm at $4 5 ^ { \circ }$ to a $1 / e ^ { 2 }$ beam radius of 225 µm inside the Nd:YAG rod. After the beam shaping and focusing optics, the maximum pump power incident on the Nd:YAG rod was 14.2 W of which 94% was absorbed. The probe beam for the Mach–Zehnder interferometer was provided by a low-power diode-pumped single-frequency Nd:YLF ring laser operating at 1.053 µm. The probe beam was carefully aligned to propagate collinearly with the diode-pump beam and hence along the axis of the thermally induced lens. The output from the interferometer was relay-imaged on to an arrangement of two detectors. By scanning the position of one of the interferometer mirrors and adjusting the transverse position of one detector relative to the other, the thermally induced phase difference in the endpumped Nd:YAG rod as a function of transverse position was measured. The interferometer was also equipped with a noncollinear three-mirror cavity (as shown in figure 4) to allow measurements of thermal lensing under lasing conditions, and under non-lasing conditions by blocking the resonator feedback path.

The measured phase difference as a function of transverse position under lasing conditions and at the maximum available pump power is shown in figure 5. The full curve is the parabolic curve which is the best fit to the measured values of phase difference close to the centre of the pumped region. This curve is the phase difference as a function of position which would be expected for an ideal unaberrated lens and corresponds to a focal length of 60 mm. This includes the contributions to thermal lensing which arise from end-face curvature and stress dependence ofrefractive index, as well as the contribution from the temperature dependence of the refractive index. Using a modified interferometer arrangement we measured 8% contribution to thermal lensing due to end-face curvature. In addition, from measurements of phase difference versus transverse position for orthogonal probe beam polarizations in the Mach–Zehnder interferometer, we have determined that 6% of the total phase difference (shown in figure 5) is due to the radial stress dependence of the refractive index. In conclusion, it appears that for an end-pumped Nd:YAG, approximately 86% of the thermally induced phase distortion is due to the temperature dependence of the refractive index. From equation (6) and assuming only quantum defect heating

![](images/52ba14c240ffd59f777a8814f2cdd7fe152e78ad81202de665596ef36381bda7.jpg)  
Figure 5. Phase difference as a function of radial position under lasing conditions.

![](images/5446a1898629668d00680351e450fc572275c5bf6aa61691cc6f0426fc4e642f.jpg)

Figure 6. Phase difference as a function of radial position under non-lasing and lasing conditions.  
![](images/345851a93c0e77dd6e756062b285236aff49cbbe21145e950278c98cc66974fa.jpg)  
Figure 7. Thermal lens power at the centre of the pumped region $( r = 0 )$ versus absorbed pump power under lasing and non-lasing conditions.

(i.e. $\gamma = 0 . 2 4 )$ we calculate a focal length at the centre of the pumped region of66 mm due to the temperature dependence of the refractive index, which is in reasonable agreement with the measured value of 70 mm. Figure 6 shows, for comparison, the measured phase difference as a function of transverse position at the maximum pump power under non-lasing conditions. There is a marked difference between lasing and non-lasing conditions with the thermal lensing being a factor of two stronger under non-lasing conditions. Figure 7 shows the thermal lens power at the centre of the pumped region as a function of absorbed pump power under lasing and non-lasing conditions. The nonlinear dependence of lens power on pump power, particularly under non-lasing conditions, suggests there is a contribution to thermal loading from upconversion. From equation (13) we calculate $\beta \approx 2 . 7$ and hence $\Gamma _ { u c }$ 1.6, indicating that ETU increases the lens power under nonlasing conditions by a factor of 1.6. Hence, upconversion has a very significant impact on thermal lensing, but does not fully account for the difference between thermal lensing under lasing and non-lasing conditions. Further contributions to the thermal lens power may result from additional heat loading due to concentration quenching and/or a decrease in thermal conductivity with temperature.

## 3.2. Beam quality degradation and depolarization loss

The simplified model for degradation in beam quality (described in section 2.2) is strictly valid only in the regime $w _ { L } \ll w _ { p } .$ To confirm the validity of this model and to investigate its accuracy outside this operating regime we have performed a simple experiment measuring the increase in $M ^ { 2 }$ for a single pass of a diffraction-limited probe beam through a diode-bar-pumped Nd:YAG rod. The experimental set-up (shown in figure 8) is similar to that used for thermal lensing measurements (figure 4), but with the second arm of the interferometer removed and the detector arrangement replaced by a Coherent ModeMaster to measure the beam quality factor $M ^ { 2 }$ . The increase in $M ^ { 2 }$ was measured for a range of different probe beam sizes $w _ { L }$ under lasing and non-lasing conditions. Figure 9 shows the increase in $M ^ { 2 }$ versus ${ w _ { L } / w _ { p } }$ under lasing conditions at the maximum available pump power. It can be seen that there is a marked increase in $M ^ { \bar { 2 } }$ for $w _ { L } / w _ { p } \ > \ 1$ as expected. Also shown is the increase in $M ^ { 2 }$ , predicted by equation (10), for a pump beam with a Gaussian transverse intensity profile and a fibre delivered pump beam (see figure 2). The predicted values of $M ^ { 2 }$ for a fibre-coupled pump beam are in reasonable agreement with the experimental data up to $w _ { L } / w _ { p } \sim 1$ . For larger $w _ { L } / w _ { p } ,$ the predicted values of $M ^ { 2 }$ are higher than the measured values because the quartic phase aberration approximation is no longer a valid approximation and higher order phase aberration terms should be considered. Figure 10 shows a comparison of measured values of $M ^ { 2 }$ versus ${ w _ { L } / w _ { p } }$ under lasing and non-lasing conditions. Under non-lasing conditions the $M ^ { 2 }$ values are much larger than under lasing conditions for $w _ { L } / w _ { p } > 1$ , confirming that there is a significant increase in thermal loading under nonlasing conditions, and that as a consequence thermally induced aberrations are much stronger.

In addition to thermal lensing and its effect on beam quality, another important thermal effect is stress induced birefringence and its effect on polarization. In non-birefringent laser materials (e.g. YAG), thermally induced birefringence can lead to a significant increase in loss, due to depolarization, when attempting to select a linearly polarized output beam by inserting a polarizer into the cavity. The depolarization loss depends on a number of parameters [8], including the pump and laser beam sizes, and can be determined experimentally in the set-up shown in figure 8, with the ModeMaster replaced by a simple polarizer. The single-pass depolarization loss for an Nd:YAG rod, end-pumped by 14.2 W ofdiode power, is plotted in figure 11 as a function of the ratio ${ w _ { L } / w _ { p } }$ for both lasing and non-lasing conditions. The depolarization loss increases as the ratio ${ w _ { L } / w _ { p } }$ increases and is much larger under non-lasing conditions, consistent with a significant increase in thermal loading.

## 4. Strategies for reducing thermal effects

In the preceding sections it was shown that, even at quite modest pump powers, heat generation in end-pumped lasers can have a very detrimental effect on beam quality due to the highly aberrated nature of thermal lensing, and can result in a significant increase in cavity loss due to depolarization caused by stress induced birefringence. In this section, some simple strategies for alleviating the effects of thermal lensing and stress induced birefringence in end-pumped lasers are discussed. These strategies have the attraction that they do not add significant extra complexity to the laser design and do not result in a significant increase in cavity loss, so they are well suited for use in lasers involving low gain transitions, where the use ofintense pumping conditions in an end-pumped configuration is a necessity.

![](images/b628d0c099434213ea5eb194ac7fbbce61771684e35e013830549beaaeeccc4e.jpg)  
Figure 8. Experimental set-up for measuring degradation in beam quality and depolarization loss after a single pass through a diode-end-pumped Nd:YAG rod under lasing and non-lasing conditions.

![](images/b34c992f46950e33f2cd93fa2ca7267948c2f405973c2bb40d8df58357fee5bd.jpg)  
Figure 9. Beam quality factor $M ^ { 2 }$ versus the ratio of probe beam size, $w _ { L } .$ , to pump beam size, $w _ { p } ,$ under laser conditions at $1 4 . 2 \mathrm { W }$ incident power. Predicted $M ^ { 2 }$ factors versus ${ w _ { L } / w _ { p } }$ for Gaussian and fibre-coupled pump beams are also shown.

## 4.1. Resonator design strategy

One simple way to reduce degradation in beam quality and depolarization loss is to use a resonator design with a $\mathrm { T E M } _ { o o }$ beam radius in the laser rod, which is significantly smaller than the pump beam radius. This strategy is rather different from the situation at low pump powers where the usual practice is to use a resonator where the $\mathrm { T E M } _ { o o }$ beam radius is approximately equal to (or perhaps slightly larger) than the pump beam size to ensure that higher-order transverse modes are suppressed by the action of the lasing mode depleting the gain in the wings of the pumped region. When this approach is used in the presence of a thermal lens with strong spherical aberration then there will be appreciable degradation in the output beam. Thus, the use of a smaller $\mathrm { T E M } _ { o o }$ beam size than the pump beam size is a key requirement for obtaining good output beam quality in end-pumped lasers at high pump powers. In general, as pump power is increased, the ratio ${ w _ { L } / w _ { p } }$ must be reduced to maintain a low depolarization loss and good output beam quality for the $\mathrm { T E M } _ { o o }$ beam. The upper limit on the ratio ${ w _ { L } / w _ { p } }$ that can be used whilst ensuring a diffraction-limited output beam is difficult to calculate, but an approximate value can be obtained from equation (10). However, as pump power is increased further, requiring smaller values of ${ w _ { L } / w _ { p } }$ , a situation is eventually reached where the inversion is not depleted in the wings of the pumped region, leading to oscillation on higher-order transverse modes and hence a non-diffraction-limited output beam.

![](images/33ff0d3cb58b9875b84742e367e1bf2970651608f52bf168551832362d0ac50e.jpg)  
Figure 10. Beam quality factor $M ^ { 2 }$ versus the ratio ${ w _ { L } / w _ { p } }$ at $1 4 . 2 \mathrm { W }$ incident pump power under lasing and non-lasing conditions.

![](images/680daa8cd04b689f52f88ae71457264487f3ae3b80ba33413503badb526f236f.jpg)  
Figure 11. Depolarization loss due to thermally induced birefringence versus ${ w _ { L } } / { w _ { p } }$ under lasing and non-lasing conditions.

One solution to this problem is to use an aperture to discriminate against oscillation on higher-order modes, but this often leads to a significant increase in loss for the $\mathrm { T E M } _ { o o }$ mode and hence a reduction in efficiency. An alternative approach is to exploit the aberrated nature of thermal lensing to discriminate against unwanted transverse modes. One way to achieve this is to use a stable resonator design, but operate close to the stability edge such that d $\begin{array} { r } { { w _ { L } } / { \operatorname { d } } f _ { t h } < 0 . } \end{array}$ This approach exploits the fact that an aberrated thermal lens has a focal length which increases with radial position from the centre of the pumped region. The rationale for this design is as follows: since higher-order transverse modes have a larger transverse dimension than the $\mathrm { T E M } _ { o o }$ beam, they sample regions of longer focal length. If dw $\mathrm { \Phi } _ { L } / \mathrm { d } f _ { t h } < 0 .$ , the spot size of these higher-order modes is correspondingly reduced so that they are closer in size to the fundamental mode than would be the case for a constant value of focal length. As a result, there is a decrease in gain for higher-order modes, by virtue of their stronger spatial overlap with the fundamental mode, and hence their oscillation is suppressed. This approach allows effective suppression of the next few higher-order transverse modes without the need of an aperture and the additional loss that this necessarily introduces for the fundamental mode. Unfortunately, this approach provides only limited benefit in terms of improved beam quality at high power levels, since it does not provide strong suppression of even high-order transverse modes. However, the combination of this resonator design strategy with a somewhat larger size of aperture to suppress the higher-order modes provides an effective and relatively simple means for limited power scaling of $\mathrm { T E M } _ { o o }$ operation in end-pumped solid-state lasers.

Figure 12 shows an example of the implementation of this resonator design strategy in a Nd:YAG laser, end-pumped by a beam-shaped 20 W diode bar. The resonator design employed was a simple folded cavity, composed of two plane mirrors, one having high transmission (>96%) at the pump wavelength (809 nm) and 5% transmission at the lasing wavelength (1.064 µm), and the other with a transmission of 2% at 1.064 µm, and a curved high reflector of radius of curvature 100 mm. This simple resonator provided sufficient flexibility, via appropriate selection of arm lengths $d _ { 1 }$ and $d _ { 2 } .$ , to fulfill the requirements for $w _ { L } < w _ { \boldsymbol { \varepsilon } }$ and $\mathrm { d } w _ { L } / \mathrm { d } f _ { t h } < 0$ . The use of two output couplers allowed simultaneous monitoring of output power, beam quality (via the use of a Coherent ModeMaster), and transverse intensity profile of the output beam. It also provided the additional advantage of allowing direct determination of the laser mode size at the pumpinput mirror, and hence in the laser rod, without recourse to calculation which would require knowledge of the resonator parameters and, more problematically, the effect that the highly aberrated thermal lens would have on spot size. The 10 mm long Nd:YAG laser rod was mounted, as before, in a watercooled copper heat-sink, and positioned about 1 mm away from the pump in-coupling mirror. The pump beam from the diode bar, after re-shaping by a two-mirror beam shaper [5], had beam quality factors in orthogonal planes of $M _ { x } ^ { 2 }$ 78 and $M _ { \mathrm { v } } ^ { 2 }$ 63 and was focused to a nearly circular beam of radius 225 µm in the Nd:YAG rod. Taking into account diffraction, the average pump beam radius in the Nd:YAG rod (over two absorption lengths for the pump light) was approximately 240 $\mu \mathrm { m }$

Using the standard ABCD matrix formalism it can be shown that the condition for a decrease in the laser mode size in the rod with increasing focal length of the thermal lens can be realized by choosing an effective optical path length, $d _ { 1 }$ for arm 1 to be just less than the sum of the focal lengths of the curved high reflector and the thermal lens at $r \ = \ 0$ ( 60 mm at the maximum pump power). In this example the length $d _ { 1 }$ was set to 107 mm with the angle of incidence on the curved mirror made small $( < 5 ^ { \circ } )$ to render the effects of astigmatism negligible. The required $\mathrm { T E M } _ { o o }$ size in the laser rod can then be obtained by simply adjusting arm length $d _ { 2 } .$ Calculated values for the $\mathrm { T E M } _ { o o }$ radius at the laser rod are plotted as a function of thermal lens focal length for different values of $d _ { 2 }$ in figure 13. At the maximum available pump power of 13.6 W incident on the N:YAG rod, it was found that robust $\mathrm { T E M } _ { o o }$ operation $( M ^ { 2 } < 1 . 1 )$ could be achieved for an arm length d of approximately 66 mm with the aid of a large aperture of diameter 0.8 mm located in arm 1 at a distance of approximately 60 mm from the pump in-coupling mirror. The beam radius in the rod was measured as ${ \approx } 1 8 0 \mu \mathrm { m }$ , which is in good agreement with the calculated value of 188 $\mu \mathrm { m }$ based on a weighted average value of thermal lens power across the laser beam of $1 2 . 2 ~ \mathrm { m } ^ { - 1 }$ . The $\mathrm { T E M } _ { o o }$ beam diameter at the location of the aperture was calculated to be ${ \approx } 2 4 0 $ µm, and hence the aperture causes negligible loss for the $\mathrm { T E M } _ { o o }$ mode. In the standard approach to resonator design [28, 29], where the emphasis is placed on dynamic stability (i.e. the change of laser mode size with change in thermal lens focal length is small), $\mathrm { T E M } _ { o o }$ selection can only be accomplished with an aperture diameter that is much closer to the diameter of the laser mode, with the result that there is a significant increase in loss for the $\mathrm { T E M } _ { o o }$ beam. In the approach described here, the condition d $v _ { L } / \mathrm { d } f _ { t h } < 0$ helps to suppress the first few higher-order transverse modes via increasing their spatial overlap with the $\mathrm { T E M } _ { o o }$ beam and hence reducing their gain. In addition, the divergence of the higher-order transverse modes is increased so that their oscillation can be suppressed with a rather large aperture, which does not cause a significant loss to the fundamental mode. Without the aperture in the cavity the laser operates on multiple transverse modes with the resulting output beam having $M ^ { 2 } > 2$ . At the maximum available pump power and with the aperture in the cavity, the laser output power was 6 W and the slope efficiency with respect to the absorbed pump was 50% (figure 14). When a Brewster-angled glass plate polarizer was placed in the cavity to produce a linearly polarized output beam, the maximum power was reduced to 5.1 W due to the effects of thermally induced birefringence. One interesting observation was that diffraction-limited $\mathrm { T E M } _ { o o }$ operation could be extended over a wider range of arm lengths $d _ { 2 } ,$ , and hence laser mode sizes, when the polarizer was present in the cavity. This can be attributed to the additional transverse mode discrimination provided by the polarizer by virtue of the fact that higherorder transverse modes with larger beam sizes see, on average, a larger stress induced birefringence and hence experience increased depolarization loss at the polarizer compared with the smaller fundamental mode.

![](images/66ab39c831af7ad3b6dd49950972ffdaeacd2e9c026a5266d51800ffc2cdf9b0.jpg)

Figure 12. Diode-bar-end-pumped Nd:YAG laser.  
![](images/44f5206c52e5a2cfa14f074f37e15464a3e7af43d0c574425374d744246afccb.jpg)  
Figure 13. Calculated values for $\mathrm { T E M } _ { o o }$ radius versus thermal lens focal length with arm length $d _ { 1 } = 1 0 7$ mm.

To provide additional confirmation of the benefits of this resonator design approach we have also investigated other resonator designs with arm lengths $d _ { 1 }$ and d<sub>2</sub> selected to give a $\mathrm { T E M } _ { o o }$ mode size that was comparable or larger than the pump beam size. In such cases the beam quality was found to be degraded with $M ^ { 2 } > 2$ due to the effect of the aberrated thermal lens.

![](images/ab8974b3e580a7d2d118e1aa29cbcd5ca9a81aea1a39e1f64efe202475ebd409.jpg)  
Figure 14. Nd:YAG output power at 1.064 µm versus absorbed pump power.

One disadvantage of this resonator design strategy is that it implies operating the laser very close to the edge of stability with the result that the laser beam size changes significantly as the pump power is varied. In addition, it should also be noted that this approach for power scaling of $\mathrm { T E M } _ { o o }$ operation has the practical limitation that as pump power is increased, the requirement for an even smaller value for ${ w _ { L } / w _ { p } }$ to avoid degradation in beam quality will eventually lead to a decrease in extraction efficiency due to poor spatial overlap with the pumped region. The power level at which this becomes an issue depends on the laser material and on the spectroscopic properties of the laser transition. For example, laser transitions with a low saturation intensity (e.g. 1.064 µm operation in $\mathrm { N d } { : } \mathrm { Y V O } _ { 4 } )$ can still be operated efficiently with relatively low ${ w _ { L } / w _ { p } }$ ratios. Nevertheless, this problem imposes a practical upper limit on power scaling via this approach.

![](images/97f4c7894566767742214cdfdb2949915011e5c32cc78fbbca682a21d9aaa4bb.jpg)  
Figure 15. Technique for reducing depolarization loss due to stress induced birefringence in a laser oscillator or amplifier using a single quarter-wave plate with its fast (or slow) axis aligned to the preferred direction of polarization defined by a polarizer.

## 4.2. Compensation ofstress-induced birefringence

Stress induced birefringence in solid-state laser materials can also be detrimental to laser performance, particularly at high pump powers. Stress induced birefringence manifests itself in two main ways: degradation in laser beam quality due to the effect known as bifocusing, and depolarization of a linearly polarized beam [8]. The latter can lead to a significant increase in cavity loss and hence a reduction in efficiency if a polarizer is included in the cavity for the purpose of selecting a linearly polarized output. The problem of stress induced birefringence is particularly severe in low-gain end-pumped solid-state lasers where the requirement for high pump intensities leads to high thermal loading densities, and also because even a small increase in cavity loss can result in a significant reduction in output power for low-gain transitions.

There are a number of well established techniques for reducing the effects of stress induced birefringence. For example, using two laser rods with a $9 0 ^ { \circ }$ optical rotator between the rods [30, 31], or, in a single laser rod cavity configuration, a Porro prism and quarter-wave plate can be used [32]. Both techniques can provide a high degree of compensation of the effects of stress induced birefringence, but add significant extra complexity to the cavity design and are difficult to implement in low-gain end-pumped solid-state lasers which employ small beam sizes.

A simple alternative technique [33] for reducing the depolarization loss due to thermally induced birefringence is to insert a standard quarter-wave plate into the resonator, between the laser rod and the mirror, with its fast (or slow) axis aligned parallel to the preferred direction of polarization as defined by an intracavity polarizer. This technique can be used in lasers which employ a single laser rod, and also, because of the low insertion loss of the quarter-wave plate and its minimal impact on cavity design, it is particularly well suited for use in lowgain and quasi-three-level lasers.

![](images/53f82c2716efeebe1ceaf4bbe283de2e76220937ba971b124b80c93ebf1c6716.jpg)  
Figure 16. Cross section of the laser rod.

The principle of operation of this technique can be understood, with the aid of figures 15 and 16, by considering the spatially varying contribution to depolarization loss across the laser beam. In a cylindrical laser rod the radial and tangential components of thermally induced stress lead to a birefringence in which the principal axes are radial and tangential, with corresponding refractive indices, $n _ { r }$ and $n _ { \phi } ,$ respectively. The net result is that after a double pass of the laser rod (figure 15), portions of the beam with different $r ,$ φ coordinates will generally experience a different change in polarization and hence different losses at the polarizer. For example, if the quarter-waveplate is absent from the arrangement in figure 15, then the depolarization loss for the portion of the beam at $r ,$ φ is given by [8]

$$
L _ {d} (r, \phi) = \sin^ {2} (2 \phi) \sin^ {2} \left(\frac {\delta}{2}\right)\tag{15}
$$

where $\delta = 2 \pi l \Delta n ( r ) / \lambda$ is the phase difference between the radial and tangential components of polarization due to the stress induced birefringence $\Delta n ( r ) = n _ { \phi } ( r ) - n _ { r } ( r )$ after a single pass of the laser rod and l is the length of the laser rod. It can be seen that rays which propagate along the $x { - } z$ and $y - z$ planes are polarized parallel to the radial or tangential components of stress and therefore do not experience a change in polarization, and consequently see negligible loss at the polarizer after a double pass of the laser rod. In contrast, rays which propagate along planes at $4 5 ^ { \circ }$ to the $x { - } z$ and $y - z$ planes will have polarization components of equal size in the radial and tangential directions, and hence will generally experience a large change in polarization after a double pass of the laser rod. In general it is these portions of the beam which provide the largest contribution to loss at the polarizer in the absence of compensation.

With the quarter-wave plate present and aligned with its fast or slow axis parallel to the polarization direction defined by the polarizer, then the spatially-dependent depolarization loss is modified according to the expression [34, 35]

$$
L _ {d} (r, \phi) = \sin^ {2} (4 \phi) \sin^ {4} \left(\frac {\delta}{2}\right).\tag{16}
$$

Now we see that, in addition to rays which propagate along the x–z and $y - z$ planes, rays which propagate along planes at $4 5 ^ { \circ }$ to the x–z and $y - z$ planes also experience negligible loss at the polarizer. This is because their polarization components in the radial and tangential directions are at $4 5 ^ { \circ }$ to the fast and slow axis of the quarter-wave plate, so are rotated by $9 0 ^ { \circ }$ prior to a second transit of the laser rod. Consequently, the phase shift between radial and tangential polarization components, due to stress induced birefringence, after the first pass of the laser rod is cancelled by a phase shift of equal magnitude but opposite sign on the second pass, with the result that there is no net change in polarization. Portions of the laser beam propagating along planes inclined at different angles still experience a loss due to depolarization, but at a reduced level compared to the situation without the quarter-wave plate. The overall result for the beam as a whole is a significant reduction in depolarization loss over the situation without the quarter-wave present. For a laser beam with a Gaussian intensity profile and $1 / e ^ { 2 }$ beam radius $w _ { L }$ and a pump beam with a ‘top-hat’ intensity profile and beam radius $w _ { p }$ , the total depolarization loss, given by ${ \cal L } _ { d } = 1 / ( 4 + A ^ { 2 } )$ without the quarter-wave plate present, is reduced to [34, 36]

$$
L _ {d} = \frac {3}{4 A ^ {4} + 2 0 A ^ {2} + 1 6}\tag{17}
$$

with the quarter-wave plate, where A is given by

$$
A = \frac {K _ {c} \lambda w _ {p} ^ {2}}{P _ {p} \eta_ {a b s} \gamma n ^ {3} \alpha C _ {B} w _ {L} ^ {2}}\tag{18}
$$

and α is the expansion coefficient and $C _ { B }$ is the photoelastic parameter, as defined in [8]. The above expressions are strictly valid only for $L _ { d } \ \ll \ 1$ and $w _ { L } \ < \ w _ { p } ,$ but serve as a good guide to the reduction in depolarization loss achievable via this simple scheme with $w _ { L } \ \sim \ w _ { p }$ For example, in a Nd:YAG laser operating at 946 nm with $\gamma = 0 . 1 4$ , 10 W of absorbed pump power and a spot size ratio, $w _ { L } / w _ { p } = 0 . 8 ,$ the effect of adding a quarter-wave plate would be to reduce the depolarization loss by a factor of >1000.

This technique has been successfully applied to a number of low-gain lasers with dramatic improvement in output power for linearly polarized operation. For example, figure 17(a) shows the laser output power versus pump power for a diode-bar end-pumped three-mirror fold-cavity Nd:YAG laser operating on the low-gain, quasi-three-level transition at 946 nm. It can be seen that the result of adding a quarterwave plate to the cavity is a 50% increase in linearly polarized output power. Figure 17(b) shows that without the quarter-wave plate present the additional cavity loss due to depolarization increases very sharply with pump power to a value of 1.7% at the maximum pump power, and would be expected to rise even more with further increases in pump power, resulting in a drop in laser power. In contrast, with the quarter-wave plate present, the loss due to depolarization is less than 0.0006% at the maximum pump power. The large reduction in depolarization loss achievable via this approach suggests that further power scaling of linearly polarized operation should be achievable via this simple technique.

(a)  
![](images/2c0b75ad9d766e4872604c871678869d62f5c8efd557b47eedf929e87290ec03.jpg)  
(b)

![](images/77554477d4fe6959be1b901cdd7c593bba87af212c7c015d25306bbdabb94a9e.jpg)  
Figure 17. (a) Nd:YAG laser output power at 946 nm versus incident pump power with and without the quarter-wave plate present in the cavity. (b) Depolarization loss versus incident pump power without the quarter-wave plate present in the cavity.

## 5. Discussion

The resonator design strategy and quarter-wave plate compensation scheme described in the previous section, when combined, provide an attractive counter-measure against the effects of heat loading on the performance of end-pumped solid-state lasers, whilst maintaining the simplicity of cavity design characteristic of lower power lasers. Unfortunately, they do not allow output powers from end-pumped lasers to be scaled indefinitely, since they only alleviate the problems of aberrated thermal lensing and stress induced birefringence. The power level up to which these techniques can provide effective reliefagainst the effects ofheat generation depends on many factors, and hence is difficult to calculate. Nevertheless, it is worthwhile considering the main limiting factors to see if there are any practical ways to improve power scalability. The first, and most obvious limiting factor is the fraction of pump light converted to heat. This can be reduced by operating on a laser transition which terminates in the ground level manifold and by pumping directly into the upper manifold of the laser transition. Such a pumping scheme may be unfavourable from a spectroscopic point of view, perhaps requiring a small pump beam size and/or perhaps a long laser rod to efficiently absorb all the pump light, but would be very attractive by virtue of the lower fractional heating leading to reduced degradation in beam quality and lower depolarization loss. A further measure which might significantly reduce heat dissipation would be to use a longer laser rod with lower active ion concentration. This would serve to reduce extra contributions to thermal loading due to ETU and concentration quenching. Both of these measures emphasize the need for a high-power pump source with good beam quality to allow focusing to small beam sizes whilst minimizing diffraction spreading of the pump beam over a long length of laser material.

The degradation in beam quality due to aberrated thermal lensing can also be reduced by using a pump beam with a ‘tophat’ transverse intensity profile. In section 2, it was shown that the pump beam profile from a fibre-coupled diode bar results in a more weakly aberrated thermal lens than a pump beam with a Gaussian intensity profile. Further modification of the pump beam profile towards a ‘top-hat’ beam profile would reduce the non-parabolic aberrations even further, and hence would allow a corresponding improvement in beam quality at higher power levels. Re-shaping of the pump beam would necessarily result in a reduction in pump beam brightness, once again emphasizing the need to start with a high-quality pump beam. Thus, the present limitation on power scalability of $\mathrm { T E M } _ { o o }$ operation in simple end-pumped lasers is in many respects due to the poor brightness and limited choice of operating wavelengths from high-power diode pump sources, which in turn limit the scope for minimizing heat loading and its adverse effect on laser performance.

Given the present limitations of high-power diode pump lasers, one attractive solution is to employ a fibre-bulk hybrid laser scheme, where a high-power diode-pumped double-clad fibre laser is used to end pump a ‘bulk’ solidstate laser. Cladding-pumped fibre lasers [37] have the attraction of a geometry which allows for simple thermal management compared to conventional solid-state lasers. The heat generated can be dissipated over a long length of fibre, thus minimizing the risk of damage. In addition, the output beam quality is determined by the waveguiding properties of the active-ion doped core, which can be easily tailored to produce a single spatial mode. However, as laser devices themselves, they suffer from the disadvantage that the relatively small core area limits the energies which can be extracted in pulsed (Q-switched) mode of operation [38]. In addition, the combination of small core sizes and long device lengths leads to low thresholds for nonlinear effects such as stimulated Brillouin scattering [39], which can also limit the maximum output power in a particular mode of operation. Scaling to higher power levels can be achieved by using larger multimode cores, but often at the expense of poorer beam quality. Nevertheless, much better beam quality and much higher brightness are achievable compared to the original highpower diode pump source. A further important feature of fibre lasers is that by doping with the appropriate active ion, their lasing wavelength can be selected, via the use of a simple bulk grating or in-fibre Bragg gratings to match the absorption bands for in-band pumping of many bulk solid-state lasers, a procedure which is facilitated in a glass host due to the broad emission spectrum. This combination of wavelength flexibility and high brightness makes cladding-pumped fibre lasers excellent pump sources for brightness scaling of ‘bulk solid-state lasers. Preliminary results for a cladding-pumped Tm-doped silica fibre laser at 1.91 µm pumping a ‘bulk Ho:YAG laser are reported in [40]. A further attraction of this approach is that, due to the high levels of pump brightness achievable, it should be possible, via the use of appropriate beam conditioning optics, to re-shape the pump beam profile to be more like a ‘top-hat’ profile, reducing thermally induced spherical aberration and hence offering the prospect of higher $\mathrm { T E M } _ { o o }$ powers from simple end-pumped solid-state lasers.

## 6. Conclusions

In end-pumped solid-state lasers employing edge-cooled rod geometries, thermal lensing appears to present the most difficult obstacle to scaling of $\mathrm { T E M } _ { o o }$ powers. The main problem is the highly-aberrated nature of the thermal lens, due to the non-uniform transverse intensity profile of the pump beam, which can result in a significant degradation in beam quality. An approximate analytical treatment of therma lensing and degradation in beam quality indicates that the transverse intensity profile of the pump beam is an important factor in determining the non-parabolic phase aberrations and hence the resulting beam distortion. Measurements of thermal lensing in an end-pumped Nd:YAG rod confirm its highly aberrated nature and its influence on beam quality. Measurements of thermal lensing, degradation in beam quality and depolarization loss due to stress induced birefringence, under lasing and non-lasing conditions, show that significantly more heat can be generated under non-lasing conditions, a substantial fraction of which appears to be due to ETU. This highlights the need for pump sources with improved beam quality so that longer laser rods with low active ion concentrations can be used to reduce the impact of upconversion in end-pumped configurations. A simple resonator design strategy for alleviating the degradation in beam quality due to highly aberrated thermal lensing has been described, and also a simple scheme employing a single quarter-wave plate for reducing the depolarization loss due to stress induced birefringence. These techniques have the attraction that they impose few extra constraints, with only a small increase in cavity loss, and hence can be employed in low-gain and quasi-three-level lasers. The key requirement for further power scaling of $\mathrm { T E M } _ { o o }$ operation via this resonator design strategy is an improved pump source with a flexible operating wavelength chosen to minimize quantum defect heating, a transverse intensity profile which reduces the nonparabolic aberrations, and good beam quality to allow the use of low active ion concentrations to minimize extra heat loading due to upconversion and concentration quenching. There is limited scope for achieving these operating characteristics directly with the present generation of high-power diode pump sources. However, high-power cladding-pumped fibre lasers appear to have excellent characteristics as a pump source for solid-state lasers, offering flexibility operating wavelength, very good beam quality and the possibility of tailoring the shape of their output beams to further reduce thermally induced non-parabolic aberration. Hence, a hybrid laser scheme based on the use of a cladding-pumped fibre laser to end pump a conventional ‘bulk’ solid-state laser offers an attractive route to higher $\mathrm { T E M } _ { o o }$ powers.

## Appendix A. Thermal lensing in edge-cooled rods

Consider an end-pumped edge-cooled laser rod of cylindrical geometry, with radius a and length l, mounted in a cooled metal heat-sink with its outer curved surface maintained at a constant temperature, as shown in figure 1. Under steady-state conditions, the heat flux $h ( r , z )$ must satisfy the equation [15]:

$$
\nabla \cdot \boldsymbol {h} (r, z) = Q (r, z)\tag{A1}
$$

where $\boldsymbol { Q } ( \boldsymbol { r } , z )$ is the power per unit volume dissipated as heat. The heat flux results in a temperature distribution $T ( r , z )$ given by

$$
\pmb {h} (r, z) = - K _ {c} \pmb {\nabla} T (r, z)\tag{A2}
$$

where $K _ { c }$ is the thermal conductivity of the laser material. If we assume that a constant fraction γ of the absorbed pump radiation is converted to heat (i.e. independent of $r , z$ coordinates), then $Q ( r , z )$ can be written as:

$$
Q (r, z) = \alpha_ {p} \gamma I _ {p} (r) \exp (- \alpha_ {p} z)\tag{A3}
$$

where $\alpha _ { p }$ is the absorption coefficient for the pump and $I _ { p } ( r )$ is the pump intensity incident on the laser rod. Substituting (A3) into (A1) and neglecting axial heat flow yields the following expression for the radial heat flux $h ( r , z )$ [14]:

$$
\boldsymbol {h} (r, z) = \frac {\alpha_ {p} \gamma \exp (- \alpha_ {p} z)}{r} \int_ {0} ^ {r} r ^ {\prime} I _ {p} (r ^ {\prime}) \mathrm{d} r ^ {\prime}.\tag{A4}
$$

The temperature difference $\Delta T ( r , z ) = T ( 0 , z ) - T ( r , z )$ can be determined by substituting (A4) into (A2), and the phase difference $\Delta \phi ( r ) = \phi ( 0 ) - \phi ( r )$ , which results due to the temperature dependence of refractive index, can then be obtained from the expression:

$$
\Delta \phi (r) = \frac {2 \pi}{\lambda} \int_ {0} ^ {l} \Delta T (r, z) \frac {\mathrm{d} n}{\mathrm{d} T} \mathrm{d} z.\tag{A5}
$$

If we now define

$$
s (r) = \frac {2 \pi}{P _ {p}} \int_ {0} ^ {r} r ^ {\prime} I _ {p} (r ^ {\prime}) \mathrm{d} r ^ {\prime}\tag{A6}
$$

as the fraction of the total incident pump power $P _ { p }$ contained within a disc of radius $r ,$ then equation (A5) can be expressed in the form:

$$
\Delta \phi (r) = \frac {P _ {p} \gamma \eta_ {a b s} (\mathrm{d} n / \mathrm{d} T)}{K _ {c} \lambda} \int_ {0} ^ {r} \frac {s \left(r ^ {\prime}\right)}{r ^ {\prime}} \mathrm{d} r ^ {\prime}\tag{A7}
$$

where $\eta _ { a b s }$ is the fraction of pump light absorbed in the laser rod. From (A7) it can be seen that the phase distortion $\Delta \phi ( r )$ and hence the resulting beam distortion, is strongly dependent on the transverse intensity profile $I _ { p } ( r )$ of the pump beam. In general, the phase distortion $\Delta \phi ( r )$ does not have a simple quadratic dependence on r, hence the resulting thermal lens has higher-order aberrations. In such circumstances, it is convenient to think of the thermal lens as one whose focal length varies radially. The thermal lens focal length, $f _ { t h } ( r )$ can be derived from simple geometrical considerations [19] and is given by

$$
f _ {t h} (r) = \frac {2 \pi r}{\lambda \mathrm{d} \Delta \phi (r) / \mathrm{d} r}.\tag{A8}
$$

Hence from equations (A7) and (A8) we obtain the following expression for thermal lens focal length:

$$
f _ {t h} (r) = \frac {2 \pi K _ {c} r ^ {2}}{P _ {p} \gamma \eta_ {a b s} (\mathrm{d} n / \mathrm{d} T) s (r)}.\tag{A9}
$$

For a pump beam with a ‘Gaussian-like’ transverse intensity profile thermal lensing is strongest on axis $\begin{array} { r l r } { ( r } & { { } = } & { 0 ) } \end{array}$ where the focal length is simply given by $\begin{array} { r l } { f _ { t h } ( 0 ) } & { { } = } \end{array}$ $K _ { c } / ( \gamma \eta _ { a b s } I _ { p } ( 0 ) \mathrm { d } n / \mathrm { d } T )$ .

## Acknowledgments

This work was funded by the Engineering and Physical Sciences Research Council. I would also like to thank David Hanna, Paul Hardman, Markus Pollnau and Ian Musgrave for useful discussions.

## References

[1] Kane T J, Nilsson A C and Byer R L 1987 Opt. Lett. 12 175–7

[2] Trutna W R, Donald D K and Nazarathy M 1987 Opt. Lett. 12 248–50

[3] Zayhowski J J and Mooradian A 1989 Opt. Lett. 14 24–6

[4] Malcolm G P A, Curley P F and Ferguson A I 1990 Opt. Lett. 15 1303–5

[5] Clarkson W A and Hanna D C 1996 Opt. Lett. 21 375–7

[6] Clarkson W A, Koch R and Hanna D C 1996 Opt. Lett. 21 737–9

[7] Czeranowsky C, Kellner T and Huber G 1999 Technical Digest ofConference ofLasers and Electro-Optics (Washington, DC: Optical Society of America) pp 3–4

[8] Koechner W 1996 Solid-State Laser Engineering (Springer Series in Optical Science) (Berlin: Springer) pp 393–451

[9] Cousins A K 1992 IEEE Trans. Quantum Electron. 28 1057–69

[10] Pfistner C, Weber R, Weber H P, Merazzi S and Gruber R 1994 IEEE Trans. Quantum Electron. 30 1605–15

[11] Tidwell S C, Seamans J F, Bowers M S and Cousins A K 1992 IEEE Trans. Quantum Electron. 28 997–1009

[12] Rutherford T S, Tulloch W M, Gustafson E K and Byer R L 2000 Trends in Optics and Photonics—Advanced Solid-State Lasers vol 34 (Washington, DC: Optical Society of America) pp 16–20

[13] Konno K, Fujikawa S and Yasui K 2001 Technical Digest of Advanced Solid-State Lasers (Washington, DC: Optical Society of America) pp 9–11

[14] Karszewski M, Brauch U, Contag K, Erhard S, Giesen A, Johannsen I, Stewen C and Voss A 1998 Trends in Optics and Photonics—Advanced Solid-State Lasers vol 19 (Washington, DC: Optical Society of America) pp 296–9

[15] Innocenzi M E, Yura H T, Fincher C L and Fields R A 1990 Appl. Phys. Lett. 56 1831–3

[16] Brown D C 1998 IEEE Trans. Quantum Electron. 34 560–72

[17] Fan T Y 1993 IEEE Trans. Quantum Electron. 29 1457–9

[18] Guy S, Bonner C L, Shepherd D P, Hanna D C, Tropper A C and Ferrand B 1998 IEEE Trans. Quantum Electron. 34 900–9

[19] Clarkson W A and Hanna D C 1998 Optical Resonators—Science and Engineering ed R Kossowsky et al (Dordrecht: Kluwer) pp 327–61

[20] Clarkson W A and Hanna D C 1989 J. Modern Opt. 36 483–98

[21] Siegman A E 1993 Appl. Opt. 32 5893–901

[22] Pollnau M, Hardman P J, Kern M A, Clarkson W A and Hanna D C 1998 Phys. Rev. B 58 16 076–92

[23] Hardman P J, Clarkson W A, Friel G J, Pollnau M and Hanna D C 1999 IEEE Trans. Quantum Electron. 35 647–55

[24] Blows J L, Omatsu T, Dawes J, Pask H and Tateda M 1998 IEEE Photonics Technol. Lett. 10 1727–9

[25] Musgrave I O, Clarkson W A and Hanna D C 2001 Technical Digest ofConference on Lasers and Electro-Optics 2001 paper CTuM26

[26] Guyot Y, Manaa H, Rivoire J Y, Moncorge R, Garnier N, Descroix E, Bon M and Laporte P 1995 Phys. Rev. B 51 784–99

[27] Pollnau M, Hardman P J, Clarkson W A and Hanna D C 1998 Opt. Commun. 147 203–11

[28] De Silvestri S, Laporta P and Magni V 1987 IEEE Trans. Quantum Electron. 23 1999–2003

[29] Magni V 1986 Appl. Opt. 25 107–17

[30] Scott W C and de Wit M 1971 Appl. Phys Lett. 18 3–4

[31] Lu Q, Kugler N, Weber H, Dong S, Muller N and Wittrock U 1996 Opt. Quantum Electron. 28 57–69

[32] Lundstrom E A 1983 US Patent No 4408334

[33] Clarkson W A, Felgate N S and Hanna D C 1999 Opt. Lett. 24 820–2

[34] Fluck R, Hermann M R and Hackel L A 2000 Appl. Phys. Lett. 76 1513–15

[35] Hua R, Wada S and Tashiro H 2000 Opt. Commun. 175 189–200

[36] Clarkson W A, Felgate N S and Hanna D C 1998 Technical Digest ofConference on Lasers and Electro-Optics 1998 pp 102–3

[37] Dominic V, MacCormack S, Waarts R, Sanders S, Bicknese S, Dohle R, Wolak E, Yeh P S and Zucker E 1999 Electron. Lett. 35 1158–9

[38] Renaud C C, Offerhaus H L, Alvarez-Chavez J A, Nilsson J, Clarkson W A, Turner P W, Richardson D J and Grudinin A B 2001 IEEE Trans. Quantum Electron. 37 199–206

[39] Agrawal G P 1995 Nonlinear Fiber Optics (San Diego, CA: Academic) p 370

[40] Barnes N P, Clarkson W A, Hanna D C, Matera V and Walsh B M 2001 Conference on Lasers and Electro-Optics paper CThV3