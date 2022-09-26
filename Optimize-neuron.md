# The opt_neuron class
CompNeuroPy provides the `opt_neuron` class which can be used to define your optimization of an ANNarchy neuron model (tuning the parameters). You can either optimize your neuron model to some data or try to reproduce the dynamics of a different neuron model (for example to reduce a more complex model). In both cases, you have to define the experiment which generates the data of interest with your neuron model.

## Arguments of the `opt_neuron` class:
* `experiment`: _CompNeuroPy Experiment class_ || the experiment class has to contain the `run()` function which defines the simulations and recordings
* `get_loss_function`: _function_ || function which takes two arguments (described below) and calculates the loss
* `variables_bounds`: _dictionary_ || keys = parameter names, values = either list with len=2 (lower and upper bound) or a single value (constant parameter)
* `neuron_model`: _ANNarchy Neuron object_ || the neuron model used during optimization
* `results_soll`: _dictionary_ || _optional, default=None_ || the target data which can be used by the `get_loss_function` (second argument). Either provide `results_soll` or `target_neuron_model`, not both!
* `target_neuron_model`: _ANNarchy Neuron object_ || _optional, default=None_ || the neuron model which produces the target data by running the experiment. Either provide `results_soll` or `target_neuron_model`, not both!
* `time_step`: _float_ || _optional, default=1_ || the time step for the simulation in ms
* `compile_folder_name`: _string_ || _optional, default="annarchy_opt_neuron"_ || the name of the annarchy compilation folder (will be stored under ./annarchy_folders)
* `num_rep_loss`: _int_ || _optional, default=1_ || only interesting for noisy simulations/models. Define, how often the model should be run to calculate a single loss value (the defined number of losses is obtained and averaged). Do not confuse this with the number of runs for optimization which is specified in the `run()` function. The absolute number of executions of the experiment is "number of runs times `num_rep_loss`".
* `method`: _string_ || _optional, default="hyperopt"_ || The tool/package used for optimization. Either `hyperopt` or `sbi`.
* `prior`: _distribution_ || _optional, default=None_ || If you use `sbi`: the prior distribution used by `sbi`. If none is given, uniform distributions between the variable bounds are assumed.
* `fv_space`: _list_ || _optional, default=None_ || If you use `hyperopt`: the search space for `hyperopt`. If none is given, uniform distributions between the variable bounds are assumed.

### An example:
<pre><code>opt = opt_neuron(
    experiment=my_exp,
    get_loss_function=get_loss,
    variables_bounds=variables_bounds,
    results_soll=get_results_target()[0],
    time_step=get_results_target()[1],
    compile_folder_name="annarchy_opt_neuron_example",
    neuron_model=my_neuron,
    method="hyperopt",
)
</code></pre>

The full example is available in the _examples/_ folder of the source code.

## Run the optimization
To run the optimization simply call the _run()_ function of the `opt_neuron` object.

### Arguments of the _run()_ function:
* `max_evals`: _int_ || number of runs (each run = sample loss(parameters)) the optimization method performs
* `results_file_name`: _string_ || _optional, default="best.npy"_ || name of the file which contains the optimization results (saved in ./dataRaw/paramter_fit/). The file contains the optimized and target results, the obtained parameters, the loss, and the SD of the loss (in case of noisy models with multiple executions of experiment per run/loss calculation)
* `sbi_plot_file`: _string_ || _optional, default="posterior.svg"_ || If you use `sbi`: the name of the figure which shows the posterior (saved in ./).

## Define the experiment
You have to define a class (parent class = CompNeuroPy class Experiment)