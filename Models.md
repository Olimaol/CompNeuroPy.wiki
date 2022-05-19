# Create a model
One can create a CompNeuroPy-model using the `generate_model` object. The `generate_model` object takes as one argument the `model_creation_function`. In this function a classical ANNarchy model is created (populations, projections). The `generate_model` object only creates a clear framework for the model. The most important thing for a CompNeuroPy-model is to define unique names for all populations and projections.

The `generate_model` object takes the following arguments:
* `model_creation_function`: `function`; python fucniton in which the populations and projecitons of the ANNarchy model are defined
* `model_kwargs`: `dictionary`; optional, `default=None`; a dictionary with the arguments of the model_creation_function
* `name`: `string`; optional, `default='model'`; name for the model
* `description`: `string`; optional, `default=''`; a short description of the model
* `do_compile`: `True/False`; optional, `default=False`; specifiy if model should be compiled after initialization
* `compile_folder_name`: `string`; optional, `default='annarchy'`; name of the annarchy compilation folder (if `do_compile==True`), annarchy compilation folders are created under `current_directory/annarchy_folders/`
