# NDface_rig 授权/激活 入口（Max 2015-2027，Py2/Py3 通用薄启动）
# 只做：定位 scripts\NDface_rig -> import try_AC(.pyd) -> 显示激活对话框
import sys

try:
	import MaxPlus
	ndfacerigtemp_path = MaxPlus.PathManager.GetScriptsDir() + "\\NDface_rig"
except ImportError:
	from pymxs import runtime as rt
	ndfacerigtemp_path = rt.GetDir(rt.name("scripts")) + "\\NDface_rig"

if ndfacerigtemp_path not in sys.path:
	sys.path.append(ndfacerigtemp_path)

try:
	import try_AC
except BaseException:
	print("No Folder scripts\\NDface_rig or try_AC.pyd missing")
	raise

try:
	from PySide2.QtWidgets import QApplication
except ImportError:
	try:
		from PySide6.QtWidgets import QApplication
	except ImportError:
		from PySide.QtGui import QApplication

if __name__ == "__main__":
	app = QApplication.instance()
	appui = try_AC.py_Dialog_ac_2015()
	appui.show()
