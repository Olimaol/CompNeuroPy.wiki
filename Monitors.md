# Create Monitors
CompNeuroPy provides a `Monitors` object that can be used to easily create and control multiple ANNarchy monitors at once. To create a `Monitors` object, all that is needed is a monitors_dictionary that defines which variables should be recorded for each model component (currently only populations are supported as components).

Here the variables _v_ and _spike_ should be recorded of the population with the name _"my_pop1"_ and the variable _v_ should be recorded from the population with the name _"my_pop2"_:

<pre><code>monitor_dictionary = {'pop;my_pop1':['v', 'spike'], 'pop;my_pop2':['v']}
mon = Monitors(monitor_dictionary)
</code></pre>

The keys of the monitor_dictionary consist of a component-type (here pop) and the name of the component. The values of the monitor_dictionary are lists of all the variables which should be recorded from the corresponding components. The names of components (populations, projections) can be provided by a CompNeuroPy model.

# Use Monitors
## Chunks and periods
In CompNeuroPy, recordings are divided into so-called chunks and periods. Chunks are simulation sections which are separated by model resets. A chunk can consist of several periods. A period represents the time span between start and pause of a monitor recording. To divide a simulation into chunks and periods, the `Monitors` object provides the three functions _start()_, _pause()_ and _reset()_.

At the beginning of a simulation the monitors do not start automatically which is why the _start()_ function must be called at least once. The _start()_ function can also be used to resume paused recordings. With the function _pause()_ recordings are paused. The function _reset()_ resets the model to the compile state and starts a new chunk for the recordings (an end of a chunk is also always an end of a period). After calling _reset()_ the monitors remain in their current mode (active or paused).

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


## Get recordings
The recordings can be obtained from the `Monitors` object using the _get_recordings()_ function. This returns a list of dictionaries (one for each chunk). The dictionaries contain the recorded data defined with the monitor_dictionary at the `Monitors` object initialization. In the results dictionaries the keys have the following structure: "component_name;variable"; the corresponding dictionary values are the recordings of the respective variable.

### An example:
<pre><code>recordings = mon.get_recordings()
y1 = recordings[0]['my_pop1;v'] ### variable v of my_pop1 from 1st chunk
y2 = recordings[1]['my_pop1;v'] ### variable v of my_pop1 from 2nd chunk
</code></pre>

## Get recording times
In addition to the recordings themselves, recording times can also be obtained from the `Monitors` object, which are very useful for later analyses. With the function _get_recording_times()_ of the `Monitors` object a `recording_times` object can be obtained. This provides the following functions:
* `.time_lims(chunk=None, period=None, compartment=None)`: _function_
   * Returns the start and end times in ms of recording of a specific chunk (by default first chunk), period (by default start of first period of chunk and end of last period of chunk) and compartment (by default first compartment from `Monitors` object)
* `.idx_lims(chunk=None, period=None, compartment=None)`: _function_
   * Returns the indizes (of the arrays containing the recordings) of start and end of recording of a specific chunk (by default first chunk), period (by default start of first period of chunk and end of last period of chunk) and compartment (by default first compartment from `Monitors` object)
* `.all()`: _function_
   * Returns a list with dictionaries (one for each chunk) which include all recording times of the corresponding chunk (for all model components and periods).

For example, if one wants to get the times for recordings from the second period of the second chunk (the simulation timestep which defines the indizes was 0.1 ms in this simulation):
<pre><code>recording_times = mon.get_recording_times()
start_time = recording_times.time_lims(chunk=1, period=1)[0] ### 200 ms
start_idx  = recording_times.idx_lims(chunk=1, period=1)[0]  ### 1000
end_time   = recording_times.time_lims(chunk=1, period=1)[1] ### 300 ms
end_idx    = recording_times.idx_lims(chunk=1, period=1)[1]  ### 2000
</code></pre>

A full example is available in the _examples/_ folder of the source code.

# Plot recordings
To get a quick overview of the recordings, CompNeuroPy provides the plot_recordings function.

`CompNeuroPy.plot_recordings(figname, recordings, time_lim, idx_lim, shape, plan, dpi=300)`  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Saves a Figure in which various recordings are plotted in separate subplots.  
&nbsp;&nbsp;&nbsp;&nbsp;  
&nbsp;&nbsp;&nbsp;&nbsp; Parameters:  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; figname: _string_  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Name for saving the figure (with directory), e.g. results/my_figure.png  
&nbsp;&nbsp;&nbsp;&nbsp;  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; recordings: _dictionary_  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; A CompNeuroPy recordings dictionary.  
&nbsp;&nbsp;&nbsp;&nbsp;  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; time_lim: _list_  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Defines the x-axis for all subplots. List contains start and end time in ms.  
&nbsp;&nbsp;&nbsp;&nbsp;  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; idx_lim: _list_  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; List contains the start and end index of the recording arrays which represent the start and end times in ms.  
&nbsp;&nbsp;&nbsp;&nbsp;  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; shape: _list_ or _tuple_  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Defines the subplot arrangement e.g. (3,2) = 3 rows, 2 columns  
&nbsp;&nbsp;&nbsp;&nbsp;  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; plan: _list_ of _strings_  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Defines which recordings are plotted in which subplot and how.  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Entries of the list have the structure: "subplot_nr;model_component_name;variable_to_plot;format", e.g. "1,my_pop1;v;line".  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; possible _formats_:  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; if variable_to_plot == spike:  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; "raster": plots a raster plot  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; "raster;style": style can be a color to set the color of the raster plot dots, e.g.: "raster;blue", complete string: "1,my_pop1;spike;raster;blue"  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; "mean": plots average firing rate of population  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; "hybrid": plots average firing rate of population with raster plot in background  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; "single": for populations wiht only one neuron, each spike = vertical line  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; "single;style": style can be a color to set the color of the vertical lines, e.g.: "single;blue", complete string: "1,my_pop1;spike;single;blue"  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; else:  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; "line": print the recorded variable as line plot, each neuron = own line
   