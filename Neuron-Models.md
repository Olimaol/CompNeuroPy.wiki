# Introduction
On this page all predefined neuron models are listed. The neuron models are either a **_template_**, i.e. their parameters are only placeholders that still have to be defined for the simulation, or they are **_ready_**, i.e. their parameters are already defined correctly (e.g. they generate a certain behavior). Of course, it is still possible to adjust the parameters of **_ready_** neuron models.

# Artificial neuron models
## integrator_neuron (_template_)
Integrator Neuron, which integrates incoming spikes with value g_ampa and emits a spike when reaching a threshold. After spike decision changes, which can be used as a stop condition
<pre><code>integrator_neuron = Neuron(
    parameters="""
        tau       = 1 : population
        threshold = 0 : population
        neuron_id = 0
    """,
    equations="""
        dg_ampa/dt = - g_ampa / tau
        ddecision/dt = 0
    """,
    spike="""
        g_ampa >= threshold
    """,
    reset="""
        decision = neuron_id
    """,
)
</code></pre>

## integrator_neuron_simple (_template_)
Integrator Neuron, which integrates incoming spikes with value g_ampa, which can be used as a stop condition
<pre><code>integrator_neuron_simple = Neuron(
    parameters="""
        tau       = 1 : population
        neuron_id = 0
    """,
    equations="""
        dg_ampa/dt = - g_ampa / tau
        r = 0
    """,
)
</code></pre>

## poisson_neuron (_template_)
Poisson neuron whose rate can be specified and is reached instantaneous.
<pre><code>poisson_neuron = Neuron(
    parameters="""
        rates   = 0
    """,
    equations="""
        p       = Uniform(0.0, 1.0) * 1000.0 / dt
    """,
    spike="""
        p <= rates
    """,
    reset="""
        p = 0.0
    """,
)
</code></pre>

## poisson_neuron_up_down (_template_)
Poisson neuron whose rate can be specified and is reached with time constants tau_up and tau_down.
<pre><code>poisson_neuron_up_down = Neuron(
    parameters="""
        rates   = 0
        tau_up   = 1 : population
        tau_down = 1 : population
    """,
    equations="""
        p       = Uniform(0.0, 1.0) * 1000.0 / dt
        dact/dt = if (rates - act) > 0:
                      (rates - act) / tau_up
                  else:
                      (rates - act) / tau_down
    """,
    spike="""
        p <= act
    """,
    reset="""
        p = 0.0
    """,
)
</code></pre>

## poisson_neuron_sin (_template_)
Poisson neuron whose rate varies with a sinus function.
<pre><code>poisson_neuron_sin = Neuron(
    parameters="""
        amplitude = 0 # in Hz
        base = 0 # in Hz
        frequency = 0 # in Hz
        phase = 0 # in sec
    """,
    equations="""
        rates = amplitude * sin((2*pi*frequency)*(t/1000-phase)) + base
        p     = Uniform(0.0, 1.0) * 1000.0 / dt
    """,
    spike="""
        p <= rates
    """,
    reset="""
        p = 0.0
    """,
)
</code></pre>

# Hodgkin Huxley-like neuron models
For variable names etc. check the implementation in the source code under CompNeuroPy.neuron_models.final_models.H_and_H_like_nm
## H_and_H_Bischop (_ready_)
Hodgkin Huxley neuron model for striatal FSI from Bischop et al. (2012).

Bischop, D. P., Orduz, D., Lambot, L., Schiffmann, S., & Gall, D. (2012). Control of Neuronal Excitability by Calcium Binding Proteins: A New Mathematical Model for Striatal Fast-Spiking Interneurons. Frontiers in Molecular Neuroscience, 5. https://www.frontiersin.org/articles/10.3389/fnmol.2012.00078

## H_and_H_Bischop_syn (_ready_)
Hodgkin Huxley neuron model for striatal FSI from Bischop et al. (2012) with conductance-based synapses/currents for AMPA and GABA.

## H_and_H_Corbit (_ready_)
Hodgkin Huxley neuron model for striatal FSI from Corbit et al. (2016).

Corbit, V. L., Whalen, T. C., Zitelli, K. T., Crilly, S. Y., Rubin, J. E., & Gittis, A. H. (2016). Pallidostriatal Projections Promote β Oscillations in a Dopamine-Depleted Biophysical Network Model. Journal of Neuroscience, 36(20), 5556–5571. https://doi.org/10.1523/JNEUROSCI.0339-16.2016

based on: Golomb, D., Donner, K., Shacham, L., Shlosberg, D., Amitai, Y., & Hansel, D. (2007). Mechanisms of Firing Patterns in Fast-Spiking Cortical Interneurons. PLOS Computational Biology, 3(8), e156. https://doi.org/10.1371/journal.pcbi.0030156

## H_and_H_Corbit_voltage_clamp (_ready_)
Hodgkin Huxley neuron model for striatal FSI from Corbit et al. (2016). Membrane potential _v_ is clamped and _I_inf_ can be recorded.

## H_and_H_Corbit_syn (_ready_)
Hodgkin Huxley neuron model for striatal FSI from Corbit et al. (2016) with conductance-based synapses/currents for AMPA and GABA.

# Izhikevich (2003)-like neuron models
based on: Izhikevich, E. M. (2003). Simple model of spiking neurons. IEEE Transactions on Neural Networks, 14(6), 1569–1572. https://doi.org/10.1109/TNN.2003.820440

## Izhikevich2003_noisy_AMPA
Standard neuron model from Izhikevich (2003) with additional conductance based synapses for AMPA and GABA currents with noise in AMPA conductance.
<pre><code>Izhikevich2003_noisy_AMPA = Neuron(
    parameters="""
        a              = 0 : population
        b              = 0 : population
        c              = 0 : population
        d              = 0 : population
        tau_ampa       = 1 : population
        tau_gaba       = 1 : population
        E_ampa         = 0 : population
        E_gaba         = 0 : population
        I_app          = 0
        increase_noise = 0 : population
        rates_noise    = 0
    """,
    equations="""
        dg_ampa/dt = ite(Uniform(0.0, 1.0) * 1000.0 / dt > rates_noise, -g_ampa/tau_ampa, -g_ampa/tau_ampa + increase_noise/dt)
        dg_gaba/dt = -g_gaba / tau_gaba
        dv/dt      = 0.04 * v * v + 5 * v + 140 - u + I_app - g_ampa*(v - E_ampa) - g_gaba*(v - E_gaba)
        du/dt      = a * (b * v - u)
    """,
    spike="""
        v >= 30
    """,
    reset="""
        v = c
        u = u + d
    """,
)
</code></pre>

## Izhikevich2003_flexible_noisy_AMPA
Flexible neuron model from Izhikevich (2003). Flexible means, the 3 factors of the quadratic equation can be changed. With additional conductance based synapses for AMPA and GABA currents with noise in AMPA conductance.
<pre><code>Izhikevich2003_flexible_noisy_AMPA = Neuron(
    parameters="""
        a              = 0 : population
        b              = 0 : population
        c              = 0 : population
        d              = 0 : population
        n2             = 0 : population
        n1             = 0 : population
        n0             = 0 : population
        tau_ampa       = 1 : population
        tau_gaba       = 1 : population
        E_ampa         = 0 : population
        E_gaba         = 0 : population
        I_app          = 0
        increase_noise = 0 : population
        rates_noise    = 0
    """,
    equations="""
        dg_ampa/dt = ite(Uniform(0.0, 1.0) * 1000.0 / dt > rates_noise, -g_ampa/tau_ampa, -g_ampa/tau_ampa + increase_noise/dt)
        dg_gaba/dt = -g_gaba / tau_gaba
        dv/dt      = n2 * v * v + n1 * v + n0 - u + I_app - g_ampa*(v - E_ampa) - g_gaba*(v - E_gaba)
        du/dt      = a * (b * v - u)
    """,
    spike="""
        v >= 30
    """,
    reset="""
        v = c
        u = u + d
    """,
)
</code></pre>

# Izhikevich (2007)-like neuron models
based on: Izhikevich, E. M. (2007). Dynamical Systems in Neuroscience. MIT Press. http://citeseerx.ist.psu.edu/viewdoc/download?doi=10.1.1.725.8216&rep=rep1&type=pdf

## Izhikevich2007
Simple neuron model equations from Izhikevich (2007).
<pre><code>Izhikevich2007 = Neuron(
    parameters="""
        C      = 0 : population # pF
        k      = 0 : population # pS * mV**-1
        v_r    = 0 : population # mV
        v_t    = 0 : population # mV
        a      = 0 : population # ms**-1
        b      = 0 : population # nS
        c      = 0 : population # mV
        d      = 0 : population # pA
        v_peak = 0 : population # mV
        I_app  = 0 # pA
    """,
    equations="""
        C * dv/dt  = k*(v - v_r)*(v - v_t) - u + I_app
        du/dt      = a*(b*(v - v_r) - u)
    """,
    spike="v >= v_peak",
    reset="""
        v = c
        u = u + d
    """,
)
</code></pre>

## Izhikevich2007_record_currents
Simple neuron model equations from Izhikevich (2007). The individual currents are separate variables which can be recorded.
<pre><code>Izhikevich2007_record_currents = Neuron(
    parameters="""
        C      = 0 : population # pF
        k      = 0 : population # pS * mV**-1
        v_r    = 0 : population # mV
        v_t    = 0 : population # mV
        a      = 0 : population # ms**-1
        b      = 0 : population # nS
        c      = 0 : population # mV
        d      = 0 : population # pA
        v_peak = 0 : population # mV
        I_app  = 0 # pA
    """,
    equations="""
        C * dv/dt  = k*(v - v_r)*(v - v_t) - u + I_app
        du/dt      = a*(b*(v - v_r) - u)
        I_u = -u
        I_k = k*(v - v_r)*(v - v_t)
        I_a = I_app
    """,
    spike="v >= v_peak",
    reset="""
        v = c
        u = u + d
    """,
)
</code></pre>

## Izhikevich2007_voltage_clamp
Simple neuron model equations from Izhikevich (2007). With voltage clamp (variable v can be set and will not change) to record I_inf. I_inf also contains the slow u-current.
<pre><code>Izhikevich2007_voltage_clamp = Neuron(
    parameters="""
        C      = 0 : population # pF
        k      = 0 : population # pS * mV**-1
        v_r    = 0 : population # mV
        v_t    = 0 : population # mV
        a      = 0 : population # ms**-1
        b      = 0 : population # nS
        c      = 0 : population # mV
        d      = 0 : population # pA
        v_peak = 0 : population # mV
        I_app  = 0 # pA
    """,
    equations="""
        C * dv/dt  = 0
        du/dt      = a*(b*(v - v_r) - u)
        I_inf      = k*(v - v_r)*(v - v_t) - u + I_app
    """,
    spike="v >= v_peak",
    reset="""
        v = c
        u = u + d
    """,
)
</code></pre>

## Izhikevich2007_syn
Simple neuron model equations from Izhikevich (2007) with conductance-based AMPA and GABA synapses/currents.
<pre><code>Izhikevich2007_syn = Neuron(
    parameters="""
        C      = 0     : population # pF
        k      = 0     : population # pS * mV**-1
        v_r    = 0     : population # mV
        v_t    = 0     : population # mV
        a      = 0     : population # ms**-1
        b      = 0     : population # nS
        c      = 0     : population # mV
        d      = 0     : population # pA
        v_peak = 0     : population # mV
        I_app  = 0     # pA
        tau_ampa = 10  : population # ms
        tau_gaba = 10  : population # ms
        E_ampa   = 0   : population # mV
        E_gaba   = -90 : population # mV
    """,
    equations="""
        dg_ampa/dt = -g_ampa/tau_ampa
        dg_gaba/dt = -g_gaba/tau_gaba
        C * dv/dt  = k*(v - v_r)*(v - v_t) - u + I_app - g_ampa*(v - E_ampa) - g_gaba*(v - E_gaba)
        du/dt      = a*(b*(v - v_r) - u)
    """,
    spike="v >= v_peak",
    reset="""
        v = c
        u = u + d
    """,
)
</code></pre>

## Izhikevich2007_noisy_AMPA
Standard neuron model from Izhikevich (2007) with additional conductance based synapses for AMPA and GABA currents with noise in AMPA conductance.
<pre><code>Izhikevich2007_noisy_AMPA = Neuron(
    parameters="""
        C              = 0 : population
        k              = 0 : population
        v_r            = 0 : population
        v_t            = 0 : population
        a              = 0 : population
        b              = 0 : population
        c              = 0 : population
        d              = 0 : population
        v_peak         = 0 : population
        tau_ampa       = 1 : population
        tau_gaba       = 1 : population
        E_ampa         = 0 : population
        E_gaba         = 0 : population
        I_app          = 0
        increase_noise = 0 : population
        rates_noise    = 0
    """,
    equations="""
        dg_ampa/dt = ite(Uniform(0.0, 1.0) * 1000.0 / dt > rates_noise, -g_ampa/tau_ampa, -g_ampa/tau_ampa + increase_noise/dt)
        dg_gaba/dt = -g_gaba/tau_gaba
        C * dv/dt  = k*(v - v_r)*(v - v_t) - u + I_app - g_ampa*(v - E_ampa) - g_gaba*(v - E_gaba)
        du/dt      = a*(b*(v - v_r) - u)
    """,
    spike="v >= v_peak",
    reset="""
        v = c
        u = u + d
    """,
)
</code></pre>

## Izhikevich2007_fsi_noisy_AMPA
Fast spiking cortical interneuron model from Izhikevich (2007) with additional conductance based synapses with noise in AMPA conductance.
<pre><code>Izhikevich2007_fsi_noisy_AMPA = Neuron(
    parameters="""
        C              = 0 : population
        k              = 0 : population
        v_r            = 0 : population
        v_t            = 0 : population
        v_b            = 0 : population
        a              = 0 : population
        b              = 0 : population
        c              = 0 : population
        d              = 0 : population
        v_peak         = 0 : population
        tau_ampa       = 1 : population
        tau_gaba       = 1 : population
        E_ampa         = 0 : population
        E_gaba         = 0 : population
        I_app          = 0
        increase_noise = 0 : population
        rates_noise    = 0
    """,
    equations="""
        dg_ampa/dt = ite(Uniform(0.0, 1.0) * 1000.0 / dt > rates_noise, -g_ampa/tau_ampa, -g_ampa/tau_ampa + increase_noise/dt)
        dg_gaba/dt = -g_gaba/tau_gaba
        C * dv/dt  = k*(v - v_r)*(v - v_t) - u + I_app - g_ampa*(v - E_ampa) - g_gaba*(v - E_gaba)
        du/dt      = if v&ltv_b: -a * u else: a * (b * (v - v_b)**3 - u)
    """,
    spike="v >= v_peak",
    reset="""
        v = c
        u = u + d
    """,
)
</code></pre>

## Izhikevich2007_Corbit_FSI_noisy_AMPA
Simple neuron model equations from Izhikevich (2007) adjusted version to fit the striatal FSI neuron model from Corbit et al. (2016) should be able to produce late spiking.
<pre><code>Izhikevich2007_Corbit_FSI_noisy_AMPA = Neuron(
    parameters="""
        C              = 0 : population # myF/cm^2
        k              = 0 : population #
        b_n            = 0 : population #
        a_s            = 0 : population #
        a_n            = 0 : population #
        v_r            = 0 : population # mV
        v_t            = 0 : population # mV
        a              = 0 : population # ms**-1
        b              = 0 : population #
        d              = 0 : population
        c              = 0 : population # mV
        v_peak         = 0 : population # mV
        x              = 0 : population
        I_app          = 0
        tau_ampa       = 1 : population
        tau_gaba       = 1 : population
        E_ampa         = 0 : population
        E_gaba         = 0 : population
        increase_noise = 0 : population
        rates_noise    = 0
    """,
    equations="""
        dg_ampa/dt = ite(Uniform(0.0, 1.0) * 1000.0 / dt > rates_noise, -g_ampa/tau_ampa, -g_ampa/tau_ampa + increase_noise/dt)
        dg_gaba/dt = -g_gaba/tau_gaba
        I = I_app - g_ampa*(v - E_ampa) - g_gaba*(v - E_gaba)
      
        C * dv/dt = k*(v - v_r)*(v - v_t) - u - n + ((abs(I))**(1/x))/((I+1e-20)/(abs(I)+ 1e-20))

        du/dt     = a*(b*(v - v_r) - u)
        ds/dt     = a_s*(pos(u)**0.1 - s)
        dn/dt     = a_n*(b_n*(pos(u)**0.1-s) - n)
    """,
    spike="v >= v_peak",
    reset="""
        v = c
        u = u + d
    """,
)
</code></pre>