# Create a simulation
A CompNeuroPy-simulation can be created using the `generate_simulation` object. Similar to the `generate_model` object, a function must be defined that contains the actual simulation (the `simulation_function`) and the `generate_simulation` object adds a clear framework. A CompNeuroPy-simulation is first initialized and can then be run multiple times.

## Arguments of the `generate_simulation` object:
* `simulation_function`: _function_ || python function in which the simulation is defined
* `simulation_kwargs`: _dictionary_ || _optional, default=None_ || a dictionary with the arguments of the simulaiton_function (e.g. names of model compartments or simulation parameters)
* `name`: _string_ || _optional, default="simulation{+sim_number}"_ || name of the simulation
* `description`: _string_ || _optional, default=""_ || a short description of the simulation
* `requirements`: _list_ || _optional, default=None_ || list with simulation_requirements classes
* `kwargs_warning`: _bool_ || _optional, default=True_ || if the simulation is run with simulation_kwargs different from the initial ones, a warning is printed (only if kwargs_warning==True) that the requirements may not be fulfilled anymore
* `monitor_object`: _CompNeuroPy Monitors object_ || _optional, default=None_ || One can assign a Monitors object of CompNeuroPy, which is used to record variables during simulations, to later have access to the information about which simulation run belongs to which recording chunk.

### An example:
<pre><code>from CompNeuroPy import generate_simulation
my_simulation = generate_simulation(simulation_function=some_simulation,            ### the most important part, this function defines the simulation
                                    simulation_kwargs={'pop':pop1, 'duration':100}, ### define the two arguments pop and duration of simulation_function
                                    name='my_simulation',                           ### you can give the simulation a name
                                    description='my simple example simulation',     ### you can give the simulation a description
                                    requirements=[req],                             ### a list of requirements for the simulation (here only a single requirement)
                                    kwargs_warning=True,                            ### should a warning be printed if simulation kwargs change in future runs
                                    monitor_object = mon)                           ### the Monitors object which is used to record variables                   
</code></pre>

A possible _simulation_function_ could be:
<pre><code>def some_simulation(pop, duration=1):
    get_population(pop).a = 5  ### adjust paramter a of pop
    get_population(pop).b = 5  ### adjust paramter b of pop
    simulate(duration)         ### simulate the duration in ms

    ### return some info
    ### will later be accessible for each run
    return {'paramter a': a, 'paramter b': b, 'a_x_duration': a*duration} 
</code></pre>

And a corresponding requirement could be:
<pre><code>from CompNeuroPy import req_pop_attr
req = {'req':req_pop_attr, 'pop':pop1, 'attr':['a', 'b']}
</code></pre>
Here, one checks if the population _pop1_ contains the attributes _a_ and _b_. The _req_pop_attr_ is a built-in requirements-class of CompNeuroPy (see below).

A more detailed example is available in the _examples/_ folder of the source code.

## Attributes and functions provided by the `generate_simulation` object:
* `.name`: _string_ || defined name of the simulation
* `.description`: _string_ || defined description of the simulation
* `.start`: _list (len = nr of runs)_ || start simulation times in ms for each run
* `.end`: _list (len = nr of runs)_ || end simulation times in ms for each run
* `.info`: _list (len = nr of runs)_ || return values of the simulation_function for each run
* `.kwargs`: _list (len = nr of runs)_ || simulation_kwargs used for each run
* `.monitor_chunk`: _list (len = nr of runs)_ || the recordings chunk for each simulation run, only available if during initialization of _generate_simulation_ a Monitors obect was provided
* `.run()`: _function_ || runs the simulation_function, uses initial simulation_kwargs or new ones (given as function argument as dict)
* `.simulation_info()`: _function_ || returns a simulation-info object which should be used to save all information of the `generate_simulation` object and provides additional analysis functions for specific simulations (see [built-in Simulation functions](https://github.com/Olimaol/CompNeuroPy/wiki/Simulation-functions))

## Simulation_functions
Just define a classic ANNarchy simulation in a function. Tip: create smaller simulations, which can be combined into larger ones. Within the functions, the ANNarchy functions _get_population()_ and _get_projection()_ can be used to access the populations and projections using the population and projection names provided by the CompNeuroPy model (pass single names or CompNeuroPy model as argument to the simulation function).

### An example:
<pre><code>from ANNarchy import simulate, get_population

def current_step(pop, t1=500, t2=500, a1=0, a2=100):
    """
        stimulates a given population in two periods with two input currents
        
        pop: population name of population, which should be stimulated with input current
             neuron model of population has to contain "I_app" as input current in pA
        t1/t2: times in ms before/after current step
        a1/a2: current amplitudes before/after current step in pA
    """
    
    ### save prev input current
    I_prev = get_population(pop).I_app
    
    ### first/pre current step simulation
    get_population(pop).I_app = a1
    simulate(t1)
    
    ### second/post current step simulation
    get_population(pop).I_app = a2
    simulate(t2)
    
    ### reset input current to previous value
    get_population(pop).I_app = I_prev
    
    ### return some additional information which could be usefull
    return {'duration':t1+t2}
</code></pre>

## Requirements
In order to perform simulations with models, the models must almost always fulfill certain requirements. For example, if the input current of a population is to be set, this population (or the neuron model) must of course have the corresponding variable. Such preconditions can be tested in advance with `simulation_requirements` objects. These only need to contain a function _run()_ to test the requirements (if requirements are not met, cause an error). In CompNeuroPy predefined `simulation_requirements` objects are available (CompNeuroPy/simulation_requirements; currently only _req_pop_attr_). In the `generate_simulation` object, the requirements are passed as arguments in a list (see above). Each requirement (list entry) must be defined as a dictionary.

Here two requirements are defined (both _req_pop_attr_). All populations of _my_model_ should contain the attribute (variable or parameter) _'I'_ and all populations of _my_other_model_ should contain the attribute _'v'_:

<pre><code>req1 = {'req':req_pop_attr, 'pop':my_model.populations, 'attr':'I'}
req2 = {'req':req_pop_attr, 'pop':my_other_model.populations, 'attr':'v'}
my_two_model_simulation = generate_simulation(...requirements=[req1, req2])
</code></pre>

As described above, new simulation_kwargs can be passed to the _run()_ function of a `generate_simulation` object. Thus, one could initially pass a particular model as simulation_kwargs and for a later run pass a different model. If the requirements are defined as shown above, it is not tested again whether the new model (e.g. _my_third_model_) also fulfills the requirements (because the requirements were defined for _my_model_ and _my_other_model_). To work around this, an argument for a `simulation_requirements` object can also be linked to a simulation_kwargs entry. Thus, if new simulation_kwargs are used, also the simulation_requirements arguments adapt. This can be done using a string, as shown in this example:

<pre><code>req1 = {'req':req_pop_attr, 'pop':"simulation_kwargs.model1.populations", 'attr':'I'}
req2 = {'req':req_pop_attr, 'pop':"simulation_kwargs.model2.populations", 'attr':'v'}
my_two_model_simulation = generate_simulation(simulation_kwargs={'model1':my_model, 'model2':my_other_model, 'parameter':5},
                                              ...
                                              requirements=[req1, req2])
...
my_two_model_simulation.run({'model1':my_third_model})
</code></pre>

Due to the string "simulation_kwargs.model1.populations" the _pop_ argument of _req1_ is now linked to _model1_ (defined in the simulation_kwargs). Thus, in the run where a different model (_my_third_model_) is used for _model1_, _req1_ is automatically tested for the new _model1_.

