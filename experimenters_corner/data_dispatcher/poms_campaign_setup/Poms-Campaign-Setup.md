Historically, campaigns in POMS have been configured to run exclusively on SAM. However, with some experiments transitioning to Data Dispatcher while others continue to utilize SAM, it's imperative for experimenters to specify the desired ***Data Handling Service*** for each campaign. By default, POMS is configured to operate with SAM, but this setting can be altered during the campaign creation or editing process as follows:
### By Campaign INI File 
* #### Section: [campaign]
	* Designate: *data_handling_service* = ***data_dispatcher***
    
		```ini
		[campaign]
	  experiment=hypot
	  poms_role=analysis
	  name=dd_sample_campaign_1
	  data_handling_service=data_dispatcher
	  state=Active
	  campaign_keywords={}
	  campaign_stage_list=dd_sample_campaign_stage_1
		```

* #### Section: [campaign_stage]
	* Designate **ONE** of the following: 
	* *data_dispatcher_dataset_query* = "some mql query" (as string)
	* *data_dispatcher_project_id* = your_project_id (as integer)
		```ini
		[campaign_stage dd_sample_campaign_stage_1]
		software_version={{version}}
		output_ancestor_depth=1
		cs_split_type=drainingn(5)
		data_dispatcher_dataset_query=files from {{namespace}}:{{dataset_name}}
		data_dispatcher_project_id={{data_dispatcher_project_id}}
		completion_pct=100.0
		merge_overrides=False
		stage_type=test
		default_clear_cronjob=False
		```

	> **Note**: The above example defined both *data_dispatcher_dataset_query* ***and*** *data_dispatcher_dataset_project_id*  for *informational purposes only*
	> *  Only one of these should be used for each campaign stage. See [usage notes](#notes-on-usage-of-data-dispatcher-fields) below for details.

## Setting Up Data Dispatcher Via GUI Editor
### Campaign Defaults
#### Data Handling Service Editor
```
In order to enable data dispatcher for your campaign, you will need to select 'data_dispatcher' as your 'data_handling_service'
```
1. In the GUI editor, double-click on your campaign
2. Click "Edit" on the ***data_handling_service*** field.
3. Select ***data_dispatcher*** from the dropdown.
	> This is set to SAM by default. As such - campaign's using SAM should update their dataset and split data here as well.
4. Click 'Accept'

Additionally, the ***Data Handling Service Editor*** provides your campaign with **default settings** for all campaign stages.
Values set at this level are carried over into campaign stages, unless overridden.
> Note: If you set a value at the campaign level, ***ALL campaign stages will have these values set***  for the specified field. 
> Stage specific values should not be set at this level. See the [Data Dispatcher Settings](#data-dispatcher-settings) section below for stage specific configuration.

After this, you will see new widgets throughout POMS, which provide data about submissions carried out through poms.
		
<center>
	<img name="Campaign_Editor_1" src="https://github.com/fermitools/poms/wiki/images/data_handling_service_editor.png">
	<label style="font-size: 12px;" for="Campaign_Editor_1">
		<br>
		<b>Figure 1</b>: Data Handling Service Editor<br/>To open the editor, click on the "Edit" button next to the <i>data_handling_service</i> field.
	</label>
</center>

* * *
### Campaign Stages
#### Data Dispatcher Settings
```
Use this field to update your Data dispatcher project settings for campaign stages. 
POMS will use these settings to create new data dispatcher projects, retrieve existing projects, and determine how to handle submissions. 
```
1. In the GUI editor, click on a campaign stage.
2. Click the "Edit" button next to the  *data_dispatcher_settings* field.
3. Provide the values that are specific to your project.
	- At a minimum, you need to provide ***ONE*** of the following:
		- project_id, use this for an existing project.
			> Note: If this value is set, POMS will ignore the dataset_query and submit this project for every submission for this campaign stage.
		- dataset_query ([MQL Format](https://metacat.readthedocs.io/en/latest/mql.html)), use this to create new projects at submission time.
			> This is useful for dynamic campaign stages and when working with datasets that are frequently modified, especially if utilizing split types.
4. Click 'Accept'

<center>
	<img name="Campaign_Editor_2" src="https://github.com/fermitools/poms/wiki/images/data_dispatcher_settings.png">
	<label style="font-size: 12px;" for="Campaign_Editor_2">
		<br>
		<b>Figure 2</b>: Data Dispatcher Settings Editor
	</label>
</center>