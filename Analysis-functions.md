# Plot recordings
To get a quick overview of the recordings, CompNeuroPy provides the plot_recordings function. Can be used togerther with the `Monitors` object.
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

# Population firing rate
* **CompNeuroPy.get_pop_rate(spikes, t_start=None, t_end=None, time_step=1, t_smooth_ms=-1)**:
    * Generates a smoothed population firing rate. Returns a list containing a time array and a firing rate array.
    * Arguments:
        * spikes: _dicitonary_
            * ANNarchy spike dict of one population
        * t_start: _float_ or _int_, optional, default = time of first spike
            * start time of analyzed data in ms
        * t_end: _float_ or _int_, optional, default = time of last spike
            * end time of analyzed data in ms
        * time_step: _float_ or _int_, optional, default = 1
            * time step of the simulation in ms
        * t_smooth_ms: _float_ or _int_, optional, default = -1
            * time window for firing rate calculation in ms, if -1 --> time window sizes are automatically detected

# Population power spectrum
* **CompNeuroPy.get_population_power_spectrum(spikes, time_step, t_start=None, t_end=None, fft_size=None)**:
    * generates power spectrum of population spikes, returns list with [frequency_arr, power_spectrum] using the Welch methode from: _Welch, P. (1967). The use of fast Fourier transform for the estimation of power spectra: a method based on time averaging over short, modified periodograms. IEEE Transactions on audio and electroacoustics, 15(2), 70-73._
    * The spike arrays are splitted into multiple arrays and then multiple FFTs are performed and the results are averaged.
    * Size of splitted signals and the time step of the simulation determine the frequency resolution and the maximum frequency:
        * maximum frequency [Hz] = 500 / time_step
        * frequency resolution [Hz] = 1000 / (time_step * fftSize)
    * Arguments:
        * spikes: _dictionary_
            * ANNarchy spike dict of one population
        * time_step: _float_
            * time step of the simulation in ms
        * t_start: _float_ or _int_, optional, default = time of first spike
            * start time of analyzed data in ms
        * t_end: _float_ or _int_, optional, default = time of last spike
            * end time of analyzed data in ms
        * fft_size: _int_, optional, default = maximum
            * signal size for the FFT (size of splitted arrays)
            * has to be a power of 2

# Numpy nan_mean without warnings
* **CompNeuroPy.get_nanmean(a, axis=None, dtype=None)**:
    * np.nanmean without printing warnings
    * Arguments:
        * a : _array_like_
            * Array containing numbers whose mean is desired. If _a_ is not an array, a conversion is attempted.
        * axis : _None_ or _int_ or _tuple of ints_, optional
            * Axis or axes along which the means are computed. The default is to compute the mean of the flattened array.
            * .. numpy versionadded:: 1.7.0
            * If this is a tuple of ints, a mean is performed over multiple axes, instead of a single axis or all the axes as before.
        * dtype : _data-type_, optional
            * Type to use in computing the mean.  For integer inputs, the default is float64; for floating point inputs, it is the same as the input dtype.

# Numpy nan_std without warnings
* **CompNeuroPy.get_nanstd(a, axis=None, dtype=None)**:
    * np.nanstd without printing warnings
    * Arguments:
        * a : _array_like_
            * Calculate the standard deviation of these values.
        * axis : _None_ or _int_ or _tuple of ints_, optional
            * Axis or axes along which the standard deviation is computed. The default is to compute the standard deviation of the flattened array.
            * .. numpy versionadded:: 1.7.0
            * If this is a tuple of ints, a standard deviation is performed over
            multiple axes, instead of a single axis or all the axes as before.
        * dtype : _dtype_, optional
            * Type to use in computing the standard deviation. For arrays of integer type the default is float64, for arrays of float types it is the same as the array type.

# Number of decimals
* **CompNeuroPy.get_number_of_decimals(nr)**:
    * get number of digits after the decimal point, e.g.:
        * 5 --> 0
        * 5.1 --> 1
        * 0.0101 --> 4
    * Arguments:
        * nr: _float_ or _int_
            * the number from which the number of digits are obtained

# Number of zero decimals
* **CompNeuroPy.get_number_of_zero_decimals(nr)**:
    * for numbers which are smaller than zero get the number of digits after the decimal point which are zero (plus 1). For the number 0 or numbers >=1 return zero, e.g.:
        * 0.12 --> 1
        * 0.012 --> 2
        * 1.012 --> 0
    * Arguments:
        * nr: _float_ or _int_
            * the number from which the number of digits are obtained

# Sample data array
* **CompNeuroPy.sample_data_with_timestep(time_arr, data_arr, timestep)**:
    * samples a data array each timestep using interpolation
    * Arguments:
        * time_arr: _array_
            * times of data_arr in ms
        * data_arr: _array_
            * array with data values from which will be sampled
        * timestep: _float_ or _int_
            * timestep in ms for sampling


# Fill gaps in time/data arrays
* **CompNeuroPy.time_data_add_nan(time_arr, data_arr, axis=0)**:
    * if there are gaps in time_arr --> fill them with respective time values
    * fill the corresponding data_arr values with nan
    * it is tried to fill the time array with continuously increasing times based on the smallest time difference found
    * there can still be discontinuities after filling the arrays (because existing time values are not changed)
    * Arguments:
        * time_arr: _1D array_
            * times of data_arr in ms
        * data_arr: _nD array_
            * the size of the specified dimension of data array must have the same length as time_arr
        * axis: _int_
            * which dimension of the data_arr belongs to the time_arr
