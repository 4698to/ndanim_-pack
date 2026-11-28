python.Init()
(
	if ((menuMan.findMenu "NDRigTool") != undefined) then
	(
		menuMan.unRegisterMenu (menuMan.findMenu "NDRigTool")
		menuMan.updateMenuBar()
	)


	macroScript NDRigTool_01 category:"NDRigTool_01" buttonText: "FaceRig"
	(
		--filein ((getDir #scripts) + @"\MaxSendUnreal\FbxExporter_struat.ms")
		python.ExecuteFile((getDir #scripts) + "\\NDface_rig\\try_NDfacerig_OpenUI.py")
	)
	macroScript NDRigTool_02 category:"NDRigTool_02" buttonText: "Activate"
	(
		--filein ((getDir #scripts) + @"\MaxSendUnreal\FbxExporter_struat.ms")
		python.ExecuteFile((getDir #scripts) + "\\NDface_rig\\try_AC_OpenUI.py")
	)

	Main = menuMan.getMainMenuBar()
	Menu = menuMan.createMenu "NDRigTool"
	
	macro_name = #("NDRigTool_01","NDRigTool_02")
	theSubMenu = menuMan.createSubMenuItem "NDRigTool_01" Menu
	Main.addItem theSubMenu (Main.numItems()+1)

	for i =1 to 2 do 
	(
		Action = menuMan.createActionItem macro_name[i] macro_name[i]
		Menu.addItem Action (Menu.numItems() + 1 )
	)


	menuMan.updateMenuBar()
	
	
)
