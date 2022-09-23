# The Experiment class
With the `Experiment` class one can combine recordings and simulations in one place. It is mainly thought of as a helper class for the `opt_neuron` class, but of course, can also be used separately.

## Arguments of the `Experiment` class:
* `reset_function`: _function_ || _optional, default=None_ || a function which resets the ANNarchy model
* `reset_kwargs`: _dictionary_ || _optional, default={}_ || arguments of the reset_function

When initializing the `Experiment` class, a custom _reset_function_ can be passed, which can be used instead of the standard ANNarchy _reset_ function. For the separate use of the `Experiment` class (without `opt_neuron`) this is not really useful.

## Usage:
The Experiment class is intended to be used as a parent class as in the following example:
<pre><code>class my_exp(Experiment):
    """
    parent class Experiment provides the variables:
        self.mon = self.cnp.Monitors() --> a CompNeuroPy Monitors object to do recordings
        self.data = {}                 --> a dictionary with any optional data
    and the functions:
        self.reset()   --> resets the model and monitors
        self.results() --> returns a results object (with recordings and optional data from self.data)
    """

    def run(self, population_name):
        """
        the function which defines the experiment

        here recordings have to be defined and simulations have to be run

        to use the experiment for the opt_neuron class, the arguments have to be:
            self - the experiment object
            population_name - the name of the population which contains a single neuron. this will be automatically provided by opt_neuron
        """
        from CompNeuroPy import Monitors, generate_simulation, current_step
        from ANNarchy import dt

        ### define recordings
        self.mon = Monitors({"pop;" + population_name: ["r"]})

        ### define simulation
        ### you don't have to use the CompNeuroPy generate_simulation object
        sim_step = generate_simulation(
            simulation_function=current_step,
            simulation_kwargs={
                "pop": population_name,
                "t1": 500,
                "t2": 500,
                "a1": 0,
                "a2": 5,
            },
            kwargs_warning=False,
            name="test",
        )

        ### run simulation/recordings
        self.mon.start()
        sim_step.run()
        self.reset()  # if you want to reset the model, use the object's self.reset() function, monitors are automatically resetted too
        sim_step.run({"a2": 10})
        ### SIMULATION END

        ### optional: store anything you want in the data dict, for example infomration about the simulations
        self.data["sim"] = sim_step.simulation_info()
        self.data["population_name"] = population_name
        self.data["time_step"] = dt()
        self.data["recording_times"] = self.mon.get_recording_times()

        ### return results, use the object's self.results() function which automatically returns an object with "recordings", "monDict", and "data"
        return self.results()
</code></pre>