# Analysis Functions

This file contains the documentation for the functions defined in analysis_functions.py<br>
All functions can be imported from CompNeuroPy<br>
E.g.:<br>
from CompNeuroPy import my_raster_plot<br>
<br>
## Table of Contents

- [my_raster_plot](#my_raster_plot)
- [get_nanmean](#get_nanmean)
- [get_nanstd](#get_nanstd)
- [get_population_power_spectrum](#get_population_power_spectrum)
- [get_power_spektrum_from_time_array](#get_power_spektrum_from_time_array)
- [get_pop_rate](#get_pop_rate)
- [plot_recordings](#plot_recordings)
- [get_number_of_zero_decimals](#get_number_of_zero_decimals)
- [get_number_of_decimals](#get_number_of_decimals)
- [sample_data_with_timestep](#sample_data_with_timestep)
- [time_data_add_nan](#time_data_add_nan)
- [rmse](#rmse)
- [rsse](#rsse)
- [get_minimum](#get_minimum)
- [get_maximum](#get_maximum)

---

## my_raster_plot

Returns two vectors representing for each recorded spike 1\) the spike times and 2\) the ranks of the neurons\.<br>
The spike times are always in simulation steps \(in contrast to default ANNarchy raster\_plot\)<br>

### Parameters

- **spikes**: dict<br>
    ANNarchy spike dict of one population<br>

### Returns

- **t**: array<br>
    spike times in simulation steps<br>

- **n**: array<br>
    ranks of the neurons<br>

---

## get_nanmean

np\.nanmean without printing warnings<br>

### Parameters

- **a**: array\_like<br>
    Array containing numbers whose mean is desired\. If \`a\` is not an<br>
    array, a conversion is attempted\.<br>

- **axis**: None or int or tuple of ints, optional<br>
    Axis or axes along which the means are computed\. The default is to<br>
    compute the mean of the flattened array\.<br>
    <br>
    \.\. numpy versionadded\:\: 1\.7\.0<br>
    <br>
    If this is a tuple of ints, a mean is performed over multiple axes,<br>
    instead of a single axis or all the axes as before\.<br>

- **dtype**: data\-type, optional<br>
    Type to use in computing the mean\.  For integer inputs, the default<br>
    is \`float64\`; for floating point inputs, it is the same as the<br>
    input dtype\.<br>

### Returns

- **m**: ndarray, see dtype parameter above<br>
    If \`out=None\`, returns a new array containing the mean values,<br>
    otherwise a reference to the output array is returned\.<br>

---

## get_nanstd

np\.nanstd without printing warnings<br>

### Parameters

- **a**: array\_like<br>
    Calculate the standard deviation of these values\.<br>

- **axis**: None or int or tuple of ints, optional<br>
    Axis or axes along which the standard deviation is computed\. The<br>
    default is to compute the standard deviation of the flattened array\.<br>
    <br>
    \.\. numpy versionadded\:\: 1\.7\.0<br>
    <br>
    If this is a tuple of ints, a standard deviation is performed over<br>
    multiple axes, instead of a single axis or all the axes as before\.<br>

- **dtype**: dtype, optional<br>
    Type to use in computing the standard deviation\. For arrays of<br>
    integer type the default is float64, for arrays of float types it is<br>
    the same as the array type\.<br>

### Returns

- **standard\_deviation**: ndarray, see dtype parameter above\.<br>
    If \`out\` is None, return a new array containing the standard deviation,<br>
    otherwise return a reference to the output array\.<br>

---

## get_population_power_spectrum

generates power spectrum of population spikes, returns list with \[frequency\_arr, power\_spectrum\]<br>
using the Welch methode from\: Welch, P\. \(1967\)\. The use of fast Fourier transform for the estimation of power spectra\: a method based on time averaging over short, modified periodograms\. IEEE Transactions on audio and electroacoustics, 15\(2\), 70\-73\.<br>
<br>
The spike arrays are splitted into multiple arrays and then multiple FFTs are performed and the results are averaged\.<br>
<br>
Size of splitted signals and the time step of the simulation determine the frequency resolution and the maximum frequency\:<br>
maximum frequency \[Hz\] = 500 / time\_step<br>
frequency resolution \[Hz\] = 1000 / \(time\_step \* fftSize\)<br>

### Parameters

- **spikes**: dicitonary<br>
    ANNarchy spike dict of one population<br>

- **time_step**: float<br>
    time step of the simulation in ms<br>

- **t_start**: float or int, optional, default = time of first spike<br>
    start time of analyzed data in ms<br>

- **t_end**: float or int, optional, default = time of last spike<br>
    end time of analyzed data in ms<br>

- **fft_size**: int, optional, default = maximum<br>
    signal size for the FFT \(size of splitted arrays\)<br>
    has to be a power of 2<br>

### Returns

- **frequency\_arr**: array<br>
    array with frequencies<br>

- **spectrum**: array<br>
    array with power spectrum<br>

---

## get_power_spektrum_from_time_array

generates power spectrum of time signal \(returns \[frequencies,power\]\)<br>
using the Welch methode \(Welch,1967\)<br>
<br>
samplingfrequency\: to sample the arr, in Hz \-\-\> max frequency = samplingfrequency / 2<br>
fftSize\: signal size for FFT, duration \(in s\) = fftSize / samplingfrequency \-\-\> frequency resolution = samplingfrequency / fftSize<br>

### Parameters

- **arr**: array<br>
    time array, value for each timestep<br>

- **presimulationTime**: float or int<br>
    simulation time which will not be analyzed<br>

- **simulationTime**: float or int<br>
    simulation time which will not be analyzed<br>

- **simulation_dt**: float or int<br>
    simulation timestep<br>

- **samplingfrequency**: float or int, optional, default = 250<br>
    sampling frequency for sampling the time array<br>

- **fftSize**: int, optional, default = 1024<br>
    signal size for the FFT \(size of splitted arrays\)<br>
    has to be a power of 2<br>

### Returns

- **frequency\_arr**: array<br>
    array with frequencies<br>

- **spectrum**: array<br>
    array with power spectrum<br>

---

## get_pop_rate

Generates a smoothed population firing rate\. Returns a list containing a time array and a firing rate array\.<br>

### Parameters

- **spikes**: dictionary<br>
    ANNarchy spike dict of one population<br>

- **t_start**: float or int, optional, default = time of first spike<br>
    start time of analyzed data in ms<br>

- **t_end**: float or int, optional, default = time of last spike<br>
    end time of analyzed data in ms<br>

- **time_step**: float or int, optional, default = 1<br>
    time step of the simulation in ms<br>

- **t_smooth_ms**: float or int, optional, default = \-1<br>
    time window for firing rate calculation in ms, if \-1 \-\-\> time window sizes are automatically detected<br>

### Returns

- **time\_arr**: array<br>
    array with time steps in ms<br>

- **rate**: array<br>
    array with population rate<br>

---

## plot_recordings

Plots the recordings for the given recording\_times specified in plan\.<br>

### Parameters

- **figname**: str<br>
    path \+ name of figure \(e\.g\. "figures/my\_figure\.png"\)<br>

- **recordings**: list<br>
    a recordings list from CompNeuroPy obtained with the function<br>
    get\_recordings\(\) from a Monitors object\.<br>

- **recording_times**: object<br>
    recording\_times object from CompNeuroPy obtained with the<br>
    function get\_recording\_times\(\) from a Monitors object\.<br>

- **chunk**: int<br>
    which chunk of recordings should be used \(the index of chunk\)<br>

- **shape**: tuple<br>
    Defines the subplot arrangement e\.g\. \(3,2\) = 3 rows, 2 columns<br>

- **plan**: list of strings<br>
    Defines which recordings are plotted in which subplot and how\.<br>
    Entries of the list have the structure\: "subplot\_nr;model\_component\_name;variable\_to\_plot;format",<br>
    e\.g\. "1,my\_pop1;v;line"\.<br>
    mode\: defines how the data is plotted, available modes\:<br>
    \- for spike data\: raster, mean, hybrid<br>
    \- for other data\: line, mean, matrix<br>
    \- only for projection data\: matrix\_mean<br>

- **time_lim**: list, optional, default = time lims of chunk<br>
    Defines the x\-axis for all subplots\. The list contains two<br>
    numbers\: start and end time in ms\. The times have to be<br>
    within the chunk\.<br>

- **dpi**: int, optional, default = 300<br>
    The dpi of the saved figure<br>

---

## get_number_of_zero_decimals

for numbers which are smaller than zero get the number of digits after<br>
the decimal point which are zero \(plus 1\)\. For the number 0 or numbers<br>
\>=1 return zero, e\.g\.\:<br>
<br>
0\.12 \-\-\> 1<br>
0\.012 \-\-\> 2<br>
1\.012 \-\-\> 0<br>

### Parameters

- **nr**: float or int<br>
    the number from which the number of digits are obtained<br>

### Returns

- **decimals**: int<br>
    number of digits after the decimal point which are zero \(plus 1\)<br>

---

## get_number_of_decimals

get number of digits after the decimal point, e\.g\.\:<br>
<br>
5 \-\-\> 0<br>
5\.1 \-\-\> 1<br>
0\.0101 \-\-\> 4<br>

### Parameters

- **nr**: float or int<br>
    the number from which the number of digits are obtained<br>

### Returns

- **decimals**: int<br>
    number of digits after the decimal point<br>

---

## sample_data_with_timestep

samples a data array each timestep using interpolation<br>

### Parameters

- **time_arr**: array<br>
    times of data\_arr in ms<br>

- **data_arr**: array<br>
    array with data values from which will be sampled<br>

- **timestep**: float or int<br>
    timestep in ms for sampling<br>

### Returns

- **time\_arr**: array<br>
    sampled time array<br>

- **data\_arr**: array<br>
    sampled data array<br>

---

## time_data_add_nan

if there are gaps in time\_arr \-\-\> fill them with respective time values<br>
fill the corresponding data\_arr values with nan<br>
<br>
by default it is tried to fill the time array with continuously increasing times based on the smallest time difference found<br>
there can still be discontinuities after filling the arrays \(because existing time values are not changed\)<br>
<br>
but one can also give a fixed fill time step<br>

### Parameters

- **time_arr**: 1D array<br>
    times of data\_arr in ms<br>

- **data_arr**: nD array<br>
    the size of the specified dimension of data array must have the same length as time\_arr<br>

- **fill_time_step**: number, optional, default=None<br>
    if there are gaps they are filled with this time step<br>

- **axis**: int<br>
    which dimension of the data\_arr belongs to the time\_arr<br>

### Returns

- **time\_arr**: 1D array<br>
    time array with gaps filled<br>

- **data\_arr**: nD array<br>
    data array with gaps filled<br>

---

## rmse

calculates the root\-mean\-square error between two arrays<br>

### Parameters

- **a**: array<br>
    first array<br>

- **b**: array<br>
    second array<br>

### Returns

- **rmse**: float<br>
    root\-mean\-square error<br>

---

## rsse

calculates the root\-sum\-square error between two arrays<br>

### Parameters

- **a**: array<br>
    first array<br>

- **b**: array<br>
    second array<br>

### Returns

- **rsse**: float<br>
    root\-sum\-square error<br>

---

## get_minimum

Returns the minimum of the input data\.<br>

### Parameters

- **input_data**: list, np\.ndarray, tuple, or float<br>
    The input data from which the minimum is to be obtained\.<br>

### Returns

- **minimum**: float<br>
    The minimum of the input data\.<br>

---

## get_maximum

Returns the maximum of the input data\.<br>

### Parameters

- **input_data**: list, np\.ndarray, tuple, or float<br>
    The input data from which the maximum is to be obtained\.<br>

### Returns

- **maximum**: float<br>
    The maximum of the input data\.<br>

---
