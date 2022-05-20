# Create a model
One can create a CompNeuroPy-model using the `generate_model` object. The `generate_model` object takes as one argument the `model_creation_function`. In this function a classical ANNarchy model is created (populations, projections). The `generate_model` object only adds a clear framework to the model. The most important thing for a CompNeuroPy-model is to define unique names for all populations and projections. Models are created in three steps:
1. **model initialization**: the initialization of the `generate_model` object, initializes the framework of the model without creating the ANNarchy objects (populations, projections)
2. **model creation**: create the ANNarchy objects (populations, projections), i.e., run the `model_creation function`
3. **model compilation**: compile all created models

## The `generate_model` object takes the following arguments:
* `model_creation_function`: _function_ || python function in which the populations and projections of the ANNarchy model are defined
* `model_kwargs`: _dictionary_ || _optional, default=None_ || a dictionary with the arguments of the model_creation_function
* `name`: _string_ || _optional, default="model"_ || name for the model
* `description`: _string_ || _optional, default=""_ || a short description of the model
* `do_create`: _True/False_ || _optional, default=True_ || specifiy if model should be created after initialization
* `do_compile`: _True/False_ || _optional, default=True_ || specifiy if model should be compiled after initialization (only possible if do_create==True)
* `compile_folder_name`: _string_ || _optional, default="annarchy"_ || name of the annarchy compilation folder (if do_compile==True), annarchy compilation folders are created under _current_directory/annarchy_folders/_

### An example:
<pre><code>my_model = generate_model(model_creation_function=create_model,  ### the most important part, this funciton creates the model (populations, projections)
                          model_kwargs={'a':1, 'b':2},           ### define the two arguments a and b of function create_model
                          name='my_model',                       ### you can give the model a name
                          description='my simple example model', ### you can give the model a description
                          do_create=True,                        ### create the model directly
                          do_compile=True,                       ### let the model (and all models created before) compile directly
                          compile_folder_name='my_model')        ### name of the saved compilation folder
</code></pre>
A more detailed example is available in the _examples/_ folder of the source code.

## The `generate_model` object provides following variables/functions:
* `model.name`: _string_ || defined name of the model
* `model.description`: _string_ || defined description of the model
* `model.populations`: _list of strings_ || names of all populations of the model
* `model.projections`: _list of strings_ || names of all projections of the model
* `model.create()`: _function_ || creates the model (runs model_creation_function), takes the compilation folder name as argument, if not given the folder from the model initialization is used, takes do_compile as argument (True/False)
* `model.compile()`: _function_ || compiles the model (and all models created before), takes the compilation folder name as argument, if not given the folder from the model initialization is used, it will fail if model is not created



