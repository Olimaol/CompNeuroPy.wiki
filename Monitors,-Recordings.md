# Create Monitors
CompNeuroPy provides a `Monitors` object that can be used to easily create and control multiple ANNarchy monitors at once. To create a `Monitors` object, all that is needed is a monitors_dictionary that defines which variables should be recorded for each model component (currently only populations and projections are supported as components).

Here the variables _v_ and _spike_ should be recorded of the population with the name _"my_pop1"_ and the variable _v_ should be recorded from the population with the name _"my_pop2"_:

<pre><code>from CompNeuroPy import Monitors
monitor_dictionary = {'pop;my_pop1':['v', 'spike'], 'pop;my_pop2':['v']}
mon = Monitors(monitor_dictionary)
</code></pre>

The keys of the monitor_dictionary consist of a component-type (_pop_ or _proj_ here _pop_) and the name of the component (here _"my_pop1"_ and _"my_pop2"_). The key can also include a recording period (the time between two recordings), e.g. record the variables of _my_pop1_ only every 10 ms would look like this: _'pop;my_pop1;10':['v', 'spike']_. The default period is the time step of the simulation for projections and 1000 times the timestep for projections. The values of the monitor_dictionary are lists of all the variables that should be recorded from the corresponding components. The names of components (populations, projections) can be provided by a CompNeuroPy model.

# Use Monitors
## Chunks and periods
In CompNeuroPy, recordings are divided into so-called chunks and periods. Chunks are simulation sections that are separated by model resets. A chunk can consist of several periods. A period represents the time span between the start and pause of a monitor recording. To divide a simulation into chunks and periods, the `Monitors` object provides the three functions _start()_, _pause()_ and _reset()_.

At the beginning of a simulation, the monitors do not start automatically which is why the _start()_ function must be called at least once. The _start()_ function can also be used to resume paused recordings. With the function _pause()_ recordings are paused. The function _reset()_ resets the model to the compile state and starts a new chunk for the recordings (the end of a chunk is also always the end of a period, i.e. the last period of the corresponding chunk). After calling _reset()_ the monitors remain in their current mode (active or paused).

### An example:
<pre><code>### first chunk, one period
simulate(100) # 100 ms not recorded
mon.start()   # start all monitors
simulate(100) # 100 ms recorded

### second chunk, two periods
mon.reset()   # model reset, beginning of new chunk
simulate(100) # 100 ms recorded (monitors were active before reset --> still active)
mon.pause()   # pause all monitors
simulate(100) # 100 ms not recorded
mon.start()   # start all monitors
simulate(100) # 100 ms recorded
</code></pre>

The _reset()_ function of the `Monitors` object calls the ANNarchy _reset()_ function and has the same arguments. If the argument _model_ is set to False, the ANNarchy _reset()_ function is not called. This should only be done when calling the ANNarchy _reset()_ function separately. Never reset only the CompNeurpoPy `Monitors` object without the ANNarchy model, this will cause problems.

## Get recordings
The recordings can be obtained from the `Monitors` object using the _get_recordings()_ function. This returns a list of dictionaries (one for each chunk). The dictionaries contain the recorded data defined with the monitor_dictionary at the `Monitors` object initialization. In the recordings dictionaries the keys have the following structure: "component_name;variable"; the corresponding dictionary values are the recordings of the respective variable. The dictionaries always contain the time step of the simulation (key = _"dt"_) and the periods (time between recorded values) for each component (key = _"component_name;period"_).

### An example:
After the example simulation (+ recording) shown above:
<pre><code>recordings = mon.get_recordings()
y1 = recordings[0]['my_pop1;v'] ### variable v of my_pop1 from 1st chunk
y2 = recordings[1]['my_pop1;v'] ### variable v of my_pop1 from 2nd chunk
</code></pre>

## Get recording times
In addition to the recordings themselves, recording times can also be obtained from the `Monitors` object, which is very useful for later analyses. With the function _get_recording_times()_ of the `Monitors` object a `recording_times` object can be obtained. This provides the following functions:
* `.time_lims(chunk=None, period=None, compartment=None)`: _function_
   * Returns the start and end times in ms of recording of a specific chunk (by default first chunk), period (by default start of first period of chunk and end of last period of chunk) and compartment (by default first compartment from `Monitors` object)
* `.idx_lims(chunk=None, period=None, compartment=None)`: _function_
   * Returns the indizes (of the arrays containing the recordings) of start and end of recording of a specific chunk (by default first chunk), period (by default start of first period of chunk and end of last period of chunk) and compartment (by default first compartment from `Monitors` object)
* `.all()`: _function_
    * Returns a list with dictionaries (one for each chunk) which include all recording times of the corresponding chunk (for all model components and periods).
* `.combine_chunks(recordings, recordings_data_str, mode='sequential')`: _function_
    * Combines the recordings of all chunks. Returns a single time array and a single value array (of the recorded variable). Recording pauses are filled with nan values.
    * Arguments:
        * recordings: _list_
            * The recordings list which is returned by the _get_recordings()_ function of the `Monitors` object.
        * recordings_data_str: _str_
            * The recorded variable of interest is specified in the format "component_name;variable" (as in recordings dictionaries).
        * mode: _str_
            * Defines how the time array is generated, "sequential" : time is reset between chunks (all chunks start with time 0); "consecutive" : the time increases continuously between chunks (--> start time = end time of previous chunk).

For example, if one wants to get the times for recordings from the second period (idx = 1) of the second chunk (idx = 1) of the example simulation shown above:
<pre><code>recording_times = mon.get_recording_times()
start_time = recording_times.time_lims(chunk=1, period=1)[0] ### 200 ms
start_idx  = recording_times.idx_lims(chunk=1, period=1)[0]  ### 1000, if dt == 0.1
end_time   = recording_times.time_lims(chunk=1, period=1)[1] ### 300 ms
end_idx    = recording_times.idx_lims(chunk=1, period=1)[1]  ### 2000
</code></pre>

A full example is available in the _examples/_ folder of the source code.

One could combine recordings of both chunks of the example simulation shown above into a single time array and a single value array:
<pre><code>time_arr, value_arr = recording_times.combine_chunks(recordings, 'my_pop1;v', 'consecutive')
</code></pre>

# Plot recordings
To get a quick overview of the recordings, CompNeuroPy provides the plot_recordings function.

* **CompNeuroPy.plot_recordings(figname, recordings, recording_times, chunk, time_lim, shape, plan, dpi=300)**:
    * Saves a Figure in which various recordings are plotted in separate subplots.
    * Arguments:
        * figname: _string_
            * path + name of figure (e.g. "figures/my_figure.png")
        * recordings: _list_
            * a recordings list from CompNeuroPy obtained with the function _get_recordings()_ from a `Monitors` object.
        * recording_times: _object_
            * recording_times object from CompNeuroPy obtained with the function _get_recording_times()_ from a `Monitors` object.
        * chunk: _int_
            * which chunk of recordings should be used (the index of chunk)
        * shape: _list_ or _tuple_
            * Defines the subplot arrangement e.g. (3,2) = 3 rows, 2 columns
        * plan: _list_ of _strings_
            * Defines which recordings are plotted in which subplot and how. Entries of the list have the structure: "subplot_nr;model_component_name;variable_to_plot;format", e.g. "1,my_pop1;v;line".
            * possible _formats_:
                * if variable_to_plot == spike:
                    * "raster": plots a raster plot
                        * "raster;style": style can be a color to set the color of the raster plot dots, e.g.: "raster;blue", complete string: "1,my_pop1;spike;raster;blue"
                    * "mean": plots the average firing rate of the population
                    * "hybrid": plots the average firing rate of the population with a raster plot in the background
                * else:
                    * "line": print the recorded variable as a line plot, each neuron or synapse = own line
                    * "mean": each line represents the average over all neurons (--> only one line, for population data) or over all presynaptic neurons for each postsynaptic neuron (--> number o lines = number of postsynaptic neurons, for projections)
                    * "matrix": like the line plot, but each line is replaced by a color-coded row (one row for each neuron or synapse)
                    * "matrix_mean": like the mean plot, but each line is replaced by a color-coded row
        * time_lim: _list_, optional, default=[]
            * Defines the x-axis for all subplots. The list contains two numbers: start and end time in ms. The times have to be within the chunk. By default the time limits of the complete chunk.
        * dpi: _int_, optional, default=300
            * The dpi of the saved figure