# DBS Stimulator

This file contains the documentation for the functions of the DBSstimulator class<br>
DBSstimulator can be imported from CompNeuroPy<br>
E.g.:<br>
from CompNeuroPy import DBSstimulator<br>
<br>
## Table of Contents

- [init](#init)
- [on](#on)
- [off](#off)

---

## init

Initialize DBS stimulator<br>
Do this before compiling the model\!<br>

### Parameters

- **stimulated_population**: Population<br>
    Population which is stimulated by DBS<br>

- **population_proportion**: float, optional<br>
    Proportion of the stimulated population which is affected by DBS, neurons are distributed randomly, by default 1\.0<br>

- **excluded_populations_list**: list, optional<br>
    List of populations which are excluded from DBS effects, they are not affected and their axons do not generate axon spikes, by default \[\]<br>

- **dbs_depolarization**: float, optional<br>
    Depolarization effect of the DBS pulse to local soma, by default 0\.0<br>

- **orthodromic**: bool, optional<br>
    If True, DBS causes axonal spikes which are forwarded orthodromically, by default False<br>

- **antidromic**: bool, optional<br>
    If True, DBS causes axonal spikes which are forwarded antidromically, only available in spiking networks, by default False<br>

- **efferents**: bool, optional<br>
    If True, DBS affects the efferents of the stimulated population \(orthodromic and/or antidromic have to be True too\), by default False<br>

- **afferents**: bool, optional<br>
    If True, DBS affects the afferents of the stimulated population \(orthodromic and/or antidromic have to be True too\), by default False<br>

- **passing_fibres**: bool, optional<br>
    If True, DBS affects the passing fibres of the stimulated region defined in passing\_fibres\_list \(orthodromic and/or antidromic have to be True too\), by default False<br>

- **passing_fibres_list**: list of Projections, optional<br>
    List of projections which pass the DBS stimulated region and therefore are activated by DBS, by default \[\], also set passing\_fibres True\!<br>

- **passing_fibres_strength**: float or list of float, optional<br>
    Single value or list of float values between 0 and 1 defining how strong the passing fibres are activated by DBS \(0\: not activated, 1\: fully activated like the projections in the DBS stimulated region\), by default 1<br>

- **sum_branches**: bool, optional<br>
    If True, the antidromic\_prob of a presynaptic population \(defining how many axon spikes affect the pop antidromically\) of passing fibres is the sum of the passing\_fibres\_strengths of the single axon branches, by default True<br>

- **dbs_pulse_frequency_Hz**: float, optional<br>
    Frequency of the DBS pulse, by default 130 Hz<br>

- **dbs_pulse_width_us**: float, optional<br>
    Width of the DBS pulse, by default 300 us<br>

- **axon_spikes_per_pulse**: float, optional<br>
    Number of average axon spikes per DBS pulse, by default 1<br>

- **axon_rate_amp**: float or dict of float, optional<br>
    Similar to prob\_axon\_spike in spiking model\. Which rate is forwarded on axons caused by DBS\. You can specify this for each population individually by using a dictionary \(keys = Population instances\)<br>
    axon\_rate\_amp = \{pop\: 1\.5\} \-\-\> the efferent axons of pop forward a rate of 1\.5 during DBS \(all other affected projections forward the default value\)<br>
    You can specify the default value by using the key "default", e\.g\. \{pop\: 1\.5, "default"\: 1\.0\} \-\> efferent axons of all populations except pop forward a rate of 1\.0 during DBS<br>
    by default 1\.0<br>

- **seed**: int, optional<br>
    Seed for the random distribution of affected neurons based on population\_proportion, by default None<br>

- **auto_implement**: bool, optional<br>
    If True, automatically implement DBS mechanisms to the model, by default False<br>
    Only supported for Izhikevich spiking models and rate\-coded models<br>
    TODO test what happens with mixed models<br>

- **model**: generate\_model, optional<br>
    CompNeuroPy model which is used to automatically implement DBS mechanisms, should not be compiled\!, by default None<br>
    If not given, use all populations and projections of the current magic model<br>

---

## on

activate DBS<br>

### Parameters

- **population_proportion**: float, optional<br>
    Proportion of the stimulated population which is affected by DBS, neurons are distributed randomly, by default use value from initialization<br>

- **dbs_depolarization**: float, optional<br>
    Depolarization effect of the DBS pulse to local soma, by default use value from initialization<br>

- **orthodromic**: bool, optional<br>
    If True, DBS causes axonal spikes which are forwarded orthodromically, by default use value from initialization<br>

- **antidromic**: bool, optional<br>
    If True, DBS causes axonal spikes which are forwarded antidromically, only available in spiking networks, by default use value from initialization<br>

- **efferents**: bool, optional<br>
    If True, DBS affects the efferents of the stimulated population \(orthodromic and/or antidromic have to be True too\), by default use value from initialization<br>

- **afferents**: bool, optional<br>
    If True, DBS affects the afferents of the stimulated population \(orthodromic and/or antidromic have to be True too\), by default use value from initialization<br>

- **passing_fibres**: bool, optional<br>
    If True, DBS affects the passing fibres of the stimulated population \(orthodromic and/or antidromic have to be True too and there have to be passing fibres in the passing\_fibres\_list\), by default use value from initialization<br>

- **passing_fibres_strength**: float or list of float, optional<br>
    Single value or list of float values between 0 and 1 defining how strong the passing fibres are activated by DBS \(0\: not activated, 1\: fully activated like projections in DBS stimulated region\), by default use value from initialization<br>

- **sum_branches**: bool, optional<br>
    If True, the antidromic\_prob of a presynaptic population of passing fibres is the sum of the passing\_fibres\_strengths of the single axon branches, by default use value from initialization<br>

- **axon_spikes_per_pulse**: float, optional<br>
    Number of average axon spikes per DBS pulse, by default use value from initialization<br>

- **axon_rate_amp**: float or dict of float, optional<br>
    Similar to prob\_axon\_spike in spiking model\.<br>
    Which rate is forwarded on axons caused by DBS\. You can specify this for each population individually by using a dictionary \(keys = Population instances\)<br>
    axon\_rate\_amp = \{pop\: 1\.5\} \-\-\> the efferent axons of pop forward a rate of 1\.5 during DBS \(all other affected projections forward the default value\)<br>
    You can specify the default value by using the key "default", e\.g\. \{pop\: 1\.5, "default"\: 1\.0\} \-\> efferent axons of all populations except pop forward a rate of 1\.0 during DBS<br>
    If default key is missing, the default value is 1\.0\.<br>
    If a float is given, all affected projections forward the same rate, by default use value from initialization<br>

- **seed**: int, optional<br>
    Seed for the random number generator, by default use value from initialization<br>

---

## off

deactivate DBS<br>

---
