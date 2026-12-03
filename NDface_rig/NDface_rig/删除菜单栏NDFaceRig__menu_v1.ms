
(
    if ((menuMan.findMenu "NDRigTool") != undefined) then
    (
        menuMan.unRegisterMenu (menuMan.findMenu "NDRigTool")
        menuMan.updateMenuBar()
    )

)