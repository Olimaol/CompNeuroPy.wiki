# Create a simulation
A CompNeuroPy-simulation can be created using the `generate_simulation` object. Similar to the `generate_model` object, a function must be defined that contains the actual simulation (the `simulation_function`) and the generate_simulation object adds a clear framework.

## Arguments of the `generate_simulaiton` object:
* `simulation_function`: _function_ || python function in which the simulation is defined
* `simulation_kwargs`: _dictionary_ || _optional, default=None_ || a dictionary with the arguments of the simulaiton_function (e.g. names of model compartments or simulation parameters)
* `name`: _string_ || _optional, default="simulation{+sim_number}"_ || name of the simulation
* `description`: _string_ || _optional, default="" || a short description of the simulation
* `requirements`: _list_ || _optional, default=None || list with requirements objects
* `kwargs_warning`: _bool_ || _optional, default=True || if the simulation is run with simulation_kwargs different from the initial ones, a warning is printed (only if kwargs_warning==True) that the requirements may not be fulfilled anymore

### An example:
<pre><code>my_simulation = generate_simulation(simulation_function=some_simulation,            ### the most important part, this funciton defines the simulation
                                    simulation_kwargs={'pop':pop1, 'duration':100}, ### define the two arguments pop and duration of simulation_function
                                    name='my_simulation',                           ### you can give the simulation a name
                                    description='my simple example simulation',     ### you can give the simulation a description
                                    requirements=[req1, req2],                      ### a list of requirements for the simulation
                                    kwargs_warning=True)                            ### should a warning be printed if simulation kwargs change in future runs
</code></pre>
A more detailed example is available in the _examples/_ folder of the source code.
