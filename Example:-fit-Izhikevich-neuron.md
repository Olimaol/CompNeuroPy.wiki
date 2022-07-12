# Introduction
Source code available at CompNeuroPy/examples/fit_neuron
This example demonstrates how the parameters of an Izhikevich neuron (ref) can be optimized to most closely replicate data from a Hodgkin-Huxley neuron. It demonstrates how the objects experiment and opt_neuron provided by CompNeuroPy can be used. The example is divided into three Python scripts: 1. generate_H_and_H_data.py, 2. run_opt.py, 3. plot_v_I.py.

## generate_H_and_H_data.py
Here we define the experiment that will be performed with the Hodgkin-Huxley neuron to generate data that will then be replicated with the Izhikevich neuron in the same experiment.

The experiment needs as argument only a name of a population consisting of one neuron (a single Hodgkin-Huxley neuron during data generation and a single Izhikevich neuron during optimization).

<pre><code>model = H_and_H_model_Bischop()
population = model.populations[0]
</code></pre>

An experiment is defined as a Python class using the CompNeuroPy class `Experiment` as parent. The experiment combines the recording of data and the execution of simulations. This is both defined in the run() function of the defined class (e.g. `myexp`). Within the `myexp` class (i.e. also in its run() function) ANNarchy and CompNeuroPy are available locally (as self.ann and self.cnp).

<pre><code>class myexp(Experiment):

    def run(self, population):
        ### CompNeuroPy is provided locally
        cnp=self.cnp
</code></pre>

We consider before the optimization what the experiment should look like and what data we want to compare between the different neurons. The experiment should consist of two input current steps. A first positive input current step, which causes a depolarization and suprathreshold responses (spikes) and a second negative input current step, which causes a hyperpolarization. The number of spikes caused by the positive input current step and the subthreshold membrane potential response caused by the negative input current step are to be compared. Thus, the variables membrane potential _v_ and spike times _spike_ should be recorded.

<pre><code>self.mon = cnp.Monitors({'pop;'+population:['v','spike']})
</code></pre>

The input current steps can be implemented using the current_step simulation_function of CompNeuroPy.



