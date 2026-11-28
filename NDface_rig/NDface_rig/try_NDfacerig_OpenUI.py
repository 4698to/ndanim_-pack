# NDface_rig 表情助手 入口（Max 2015-2027，Py2/Py3 通用薄启动）
# 只做：定位 scripts\NDface_rig -> import try_NDfacerig(.pyd) -> 校验授权并执行加密库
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
	import try_NDfacerig
except BaseException:
	print("No Folder scripts\\NDface_rig or try_NDfacerig.pyd missing")
	raise

if __name__ == "__main__":
	appui = try_NDfacerig.try_ac_maxcode()
	appui.start()
